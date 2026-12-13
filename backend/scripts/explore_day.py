"""Milestone 3: download one day of files for every chain in the plan and profile them.

For each chain this script:
  1. lists today's published files on the chain's portal (counts per file type),
  2. downloads the Stores file and counts branches, flagging those in our area by city name
     (real geocoding comes in milestone 4),
  3. downloads one branch's PriceFull and PromoFull (a Holon-area branch when there is one),
  4. profiles them: items, barcoded vs internal codes, weighed items, field fill rates,
     prices, promotion types and club-only promotions.

It also prints the government chain roster (from israeli-prices) so we can check
how Neto Hischon and Universe are listed.

Runs from GitHub Actions. Chains that block non-Israeli IPs are recorded as blocked.
Writes out/explore/summary.json, out/explore/report.md and the raw files in out/explore/raw/.
"""

from __future__ import annotations

import json
import os
import statistics
import sys
import time
import traceback
from collections import Counter
from datetime import UTC, datetime
from decimal import Decimal
from pathlib import Path

import israeli_prices as ilp
from israeli_prices import FileType

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from sft.chains import CHAINS  # noqa: E402

OUT = Path(os.environ.get("OUT_DIR", "out/explore"))
RAW = OUT / "raw"

# Cities within roughly 10 km of Holon. Used only to pick a sample branch and give a
# first count; milestone 4 replaces this with geocoded distances.
AREA_CITIES = (
    "חולון",
    "בת ים",
    "בת-ים",
    "תל אביב",
    "תל-אביב",
    "יפו",
    "ראשון לציון",
    "ראשון-לציון",
    "אזור",
    "רמת גן",
    "רמת-גן",
    "גבעתיים",
    "בני ברק",
    "בני-ברק",
    "קרית אונו",
    "קריית אונו",
    "אור יהודה",
    "יהוד",
    "נס ציונה",
    'ראשל"צ',
    'ת"א',
)


def in_area(store) -> bool:
    text = f"{store.city or ''} {store.address or ''} {store.name or ''}"
    return any(c in text for c in AREA_CITIES)


def fill_rates(rows: list[dict]) -> dict[str, float]:
    if not rows:
        return {}
    keys = rows[0].keys()
    return {k: round(sum(r.get(k) not in (None, "") for r in rows) / len(rows), 3) for k in keys}


def profile_prices(pf) -> dict:
    items = pf.items
    dumped = [i.model_dump(exclude={"gtin"}) for i in items]
    prices = [float(i.price) for i in items if isinstance(i.price, Decimal) and i.price > 0]
    return {
        "items": len(items),
        "barcoded": sum(i.is_barcoded for i in items),
        "internal_codes": sum(not i.is_barcoded for i in items),
        "weighted": sum(bool(i.is_weighted) for i in items),
        "item_type_counts": dict(Counter(str(i.item_type) for i in items)),
        "unit_of_measure_top": Counter(i.unit_of_measure for i in items).most_common(8),
        "price_min": min(prices) if prices else None,
        "price_median": statistics.median(prices) if prices else None,
        "price_max": max(prices) if prices else None,
        "zero_or_missing_price": len(items) - len(prices),
        "fill_rates": fill_rates(dumped),
        "sample": [{k: str(v) for k, v in d.items() if v is not None} for d in dumped[:3]],
    }


def profile_promos(pr) -> dict:
    promos = pr.promotions
    club = [p for p in promos if p.club_id and not str(p.club_id).strip().startswith("0")]
    item_rows = sum(len(p.items) for p in promos)
    return {
        "promotions": len(promos),
        "promotion_item_rows": item_rows,
        "club_only": len(club),
        "club_labels": Counter(str(p.club_id) for p in promos).most_common(10),
        "reward_types": Counter(
            str(
                p.reward_type
                if p.reward_type is not None
                else (p.items[0].reward_type if p.items else None)
            )
            for p in promos
        ).most_common(10),
        "with_min_qty_over_1": sum(
            1 for p in promos if (p.min_qty or (p.items[0].min_qty if p.items else None) or 0) > 1
        ),
        "with_min_purchase_amount": sum(1 for p in promos if p.min_purchase_amount),
        "is_coupon": sum(1 for p in promos if p.is_coupon),
        "sample_descriptions": [p.description for p in promos[:8]],
    }


def explore_chain(chain) -> dict:
    res: dict = {"key": chain.key, "name": chain.name_en, "ip_slug": chain.ip_slug}
    if not chain.ip_slug:
        res["status"] = "no_source"
        return res
    started = time.time()
    try:
        adapter = ilp.get_adapter(chain.ip_slug)
        counts: Counter = Counter()
        newest: dict[str, str] = {}
        for ref in adapter.iter_files():
            counts[ref.file_type.value] += 1
            newest.setdefault(ref.file_type.value, ref.name)
            if time.time() - started > 120:
                res["listing_truncated"] = True
                break
        res["files_listed_by_type"] = dict(counts)
        res["newest_file_names"] = newest

        stores_ref = adapter.latest(FileType.STORES)
        payload = adapter.download(stores_ref)
        (RAW / chain.key).mkdir(parents=True, exist_ok=True)
        (RAW / chain.key / stores_ref.name).write_bytes(payload)
        sf = ilp.parse(payload)
        area = [s for s in sf.stores if in_area(s)]
        res["stores"] = {
            "file": stores_ref.name,
            "total": len(sf.stores),
            "in_area_by_city_name": len(area),
            "city_is_numeric_code": sum(1 for s in sf.stores if (s.city or "").strip().isdigit()),
            "fill_rates": fill_rates([s.model_dump() for s in sf.stores]),
            "area_sample": [s.model_dump() for s in area[:5]],
        }

        candidates = area or sf.stores
        for store in candidates[:5]:
            try:
                p_ref = adapter.latest(FileType.PRICE_FULL, store_id=store.store_id)
                p_raw = adapter.download(p_ref)
                (RAW / chain.key / p_ref.name).write_bytes(p_raw)
                res["sample_store"] = store.model_dump()
                res["price_file"] = {"file": p_ref.name, "bytes": len(p_raw)}
                res["prices"] = profile_prices(ilp.parse(p_raw))
                break
            except Exception as exc:  # noqa: BLE001
                res.setdefault("price_errors", []).append(f"{store.store_id}: {exc}"[:200])
        if "sample_store" in res:
            sid = res["sample_store"]["store_id"]
            try:
                r_ref = adapter.latest(FileType.PROMO_FULL, store_id=sid)
                r_raw = adapter.download(r_ref)
                (RAW / chain.key / r_ref.name).write_bytes(r_raw)
                res["promo_file"] = {"file": r_ref.name, "bytes": len(r_raw)}
                res["promos"] = profile_promos(ilp.parse(r_raw))
            except Exception as exc:  # noqa: BLE001
                res["promo_error"] = f"{type(exc).__name__}: {exc}"[:300]
        res["status"] = "ok" if "prices" in res else "partial"
    except Exception as exc:  # noqa: BLE001
        res["status"] = "error"
        res["error"] = f"{type(exc).__name__}: {exc}"[:400]
        res["trace"] = traceback.format_exc()[-1500:]
    res["seconds"] = round(time.time() - started, 1)
    return res


def main() -> int:
    RAW.mkdir(parents=True, exist_ok=True)
    roster = [c.model_dump() for c in ilp.list_chains()]
    summary = {
        "checked_at": datetime.now(UTC).isoformat(),
        "runner": os.environ.get("RUNNER_NAME", "local"),
        "gov_roster": [
            {k: c[k] for k in ("slug", "name", "name_he", "chain_id", "implemented")}
            for c in roster
        ],
        "chains": [],
    }
    only = set(filter(None, os.environ.get("CHAINS", "").split(",")))
    for chain in CHAINS:
        if only and chain.key not in only:
            continue
        print(f"== {chain.name_en}", flush=True)
        r = explore_chain(chain)
        print(f"   {r['status']} in {r.get('seconds')}s {r.get('error', '')}", flush=True)
        summary["chains"].append(r)
    (OUT / "summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2, default=str), encoding="utf-8"
    )
    report = render(summary)
    (OUT / "report.md").write_text(report, encoding="utf-8")
    print(report)
    return 0


def render(s: dict) -> str:
    lines = [
        "# One day of chain files: raw profile",
        "",
        f"Generated {s['checked_at']} on runner `{s['runner']}` by `backend/scripts/explore_day.py`.",
        "",
        "| Chain | Status | Branches | In area (by city) | Sample branch | Items | Barcoded | Weighted"
        " | Promos | Club-only |",
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for c in s["chains"]:
        st, p, r = c.get("stores", {}), c.get("prices", {}), c.get("promos", {})
        store = c.get("sample_store") or {}
        lines.append(
            f"| {c['name']} | {c['status']} | {st.get('total', '')} | "
            f"{st.get('in_area_by_city_name', '')} | {store.get('name', '') or ''} "
            f"{store.get('city', '') or ''} | {p.get('items', '')} | {p.get('barcoded', '')} | "
            f"{p.get('weighted', '')} | {r.get('promotions', '')} | {r.get('club_only', '')} |"
        )
    lines += ["", "## Errors", ""]
    for c in s["chains"]:
        if c.get("error") or c.get("promo_error") or c.get("price_errors"):
            lines.append(
                f"- **{c['name']}**: {c.get('error') or ''} {c.get('promo_error') or ''} "
                f"{'; '.join(c.get('price_errors', []))}"
            )
    lines += ["", "## Government roster (israeli-prices)", ""]
    for g in s["gov_roster"]:
        lines.append(
            f"- {g['name']} / {g['name_he']} ({g['chain_id']}), implemented={g['implemented']}"
        )
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    sys.exit(main())
