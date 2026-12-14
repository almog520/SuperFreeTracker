"""Which other chains are worth adding, and what would each cost in database space?

For every chain in the ``israeli-prices`` registry that we don't track yet (or the keys in
CANDIDATES), this:
  1. downloads the chain's store list,
  2. places each physical branch at its city centre (cached OpenStreetMap lookups) and counts
     branches within 10, 15 and 20 km of the area centre,
  3. for a chain with a branch within 20 km, downloads the nearest branch's full price file and
     counts its items,
  4. estimates the space the chain would take: branches x items x bytes per price row (measured
     on our database: about 160 bytes with indexes), plus one product row per item.

City-centre distances are rough (a branch on a city's edge can be a few km off). No database
access. Writes out/explore-chains/report.md and summary.json.
"""

from __future__ import annotations

import json
import os
import sys
import time
import traceback
from datetime import UTC, datetime
from pathlib import Path

import israeli_prices as ilp
from israeli_prices import FileType

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from sft.chains import CHAINS  # noqa: E402
from sft.geo import HOLON, haversine_km  # noqa: E402
from sft.geocode import Geocoder, is_online, load_localities, resolve_city  # noqa: E402

OUT = Path(os.environ.get("OUT_DIR", "out/explore-chains"))
RADII = (10, 15, 20)
BYTES_PER_PRICE_ROW = 160  # price_history incl. indexes, measured 2026-12-14 (171 MB / 1.09M)
BYTES_PER_PRODUCT_ROW = 250  # product incl. indexes, unbloated (storage report 2026-12-13)
# Handled elsewhere or not a shop near anyone: Super-Pharm has its own work, Wolt is delivery.
SKIP = {"super-pharm", "wolt"}


def candidates() -> list:
    tracked = {c.ip_slug for c in CHAINS}
    only = set(filter(None, os.environ.get("CANDIDATES", "").split(",")))
    out = []
    for info in ilp.list_chains(implemented_only=True):
        if only:
            if info.slug in only:
                out.append(info)
        elif info.slug not in tracked and info.slug not in SKIP:
            out.append(info)
    return out


def city_point(geo, city_he: str, tries: int = 4):
    """geo.city with retries: OpenStreetMap's free server answers 503 now and then."""
    for attempt in range(tries):
        try:
            return geo.city(city_he)
        except Exception:  # noqa: BLE001
            if attempt == tries - 1:
                return None  # counted as unplaced rather than failing the chain
            time.sleep(5 * (attempt + 1))


def explore(info, localities, geo) -> dict:
    res: dict = {"slug": info.slug, "name": info.name, "name_he": info.name_he,
                 "sector": getattr(info, "sector", None)}  # fmt: skip
    started = time.time()
    try:
        adapter = ilp.get_adapter(info.slug)
        sf = ilp.parse(adapter.download(adapter.latest(FileType.STORES)))
        placed = []
        for s in sf.stores:
            if is_online(s.name, s.address, s.sub_chain_name):
                continue
            _, city_he = resolve_city(s.city, localities, s.address, s.name)
            point = city_point(geo, city_he) if city_he else None
            dist = round(haversine_km(point, HOLON), 1) if point else None
            placed.append({"store_id": s.store_id, "name": s.name, "city": city_he, "km": dist})
        res["branches"] = len(sf.stores)
        res["physical"] = len(placed)
        res["unplaced"] = sum(1 for p in placed if p["km"] is None)
        for r in RADII:
            res[f"r{r}"] = sum(1 for p in placed if p["km"] is not None and p["km"] <= r)
        near = sorted((p for p in placed if p["km"] is not None and p["km"] <= max(RADII)),
                      key=lambda p: p["km"])  # fmt: skip
        res["nearest"] = near[:8]
        for p in near[:3]:
            try:
                pf = ilp.parse(adapter.download(
                    adapter.latest(FileType.PRICE_FULL, store_id=p["store_id"])))  # fmt: skip
                res["sample_branch"] = f"{p['name']} ({p['city']}, {p['km']} km)"
                res["items"] = len(pf.items)
                break
            except Exception as exc:  # noqa: BLE001
                res.setdefault("price_errors", []).append(f"{p['store_id']}: {exc}"[:200])
        if "items" in res:
            for r in RADII:
                rows = res[f"r{r}"] * res["items"]
                mb = (rows * BYTES_PER_PRICE_ROW + res["items"] * BYTES_PER_PRODUCT_ROW) / 1e6
                res[f"mb{r}"] = round(mb, 1) if res[f"r{r}"] else 0
        res["status"] = "ok"
    except Exception as exc:  # noqa: BLE001 - one chain failing must not stop the rest
        res["status"] = "error"
        res["error"] = f"{type(exc).__name__}: {exc}"[:300]
        print(traceback.format_exc()[-800:], flush=True)
    res["seconds"] = round(time.time() - started, 1)
    return res


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    localities = load_localities()
    geo = Geocoder()
    results = []
    for info in candidates():
        print(f"== {info.name}", flush=True)
        r = explore(info, localities, geo)
        print(f"   {r['status']} in {r['seconds']}s {r.get('error', '')}", flush=True)
        results.append(r)
        geo.save()
    summary = {"checked_at": datetime.now(UTC).isoformat(), "chains": results}
    (OUT / "summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2, default=str), encoding="utf-8"
    )
    report = render(summary)
    (OUT / "report.md").write_text(report, encoding="utf-8")
    print(report)
    return 0


def render(s: dict) -> str:
    lines = [
        "# Chains we could add",
        "",
        f"Generated {s['checked_at'][:16]}Z by `backend/scripts/explore_chains.py`. Distances "
        "are from Holon to each branch's city centre, so they are rough. Space estimate = "
        f"branches x items x {BYTES_PER_PRICE_ROW} B + one product row per item; it does not "
        "include promotions or the price history that builds up over time.",
        "",
        "| Chain | Sector | Branches | ≤10 km | ≤15 km | ≤20 km | Items (sample branch) "
        "| MB at 10 | MB at 15 | MB at 20 |",
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    ok = sorted((c for c in s["chains"] if c["status"] == "ok"),
                key=lambda c: (-c.get("r20", 0), c["name"]))  # fmt: skip
    for c in ok:
        lines.append(
            f"| {c['name']} / {c['name_he']} | {c.get('sector') or ''} | {c['physical']} "
            f"| {c['r10']} | {c['r15']} | {c['r20']} | {c.get('items', '')} "
            f"| {c.get('mb10', '')} | {c.get('mb15', '')} | {c.get('mb20', '')} |"
        )
    lines += ["", "## Nearest branches", ""]
    for c in ok:
        if c["nearest"]:
            near = ", ".join(f"{p['city']} {p['km']} km" for p in c["nearest"])
            lines.append(f"- **{c['name']}**: {near}. Sample: {c.get('sample_branch', '-')}")
            for e in c.get("price_errors", []):
                lines.append(f"  - price file error: {e}")
    errors = [c for c in s["chains"] if c["status"] != "ok"]
    if errors:
        lines += ["", "## Errors", ""]
        lines += [f"- **{c['name']}**: {c['error']}" for c in errors]
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    sys.exit(main())
