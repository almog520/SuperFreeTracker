"""Milestone 6, first look: how does each chain encode its promotions?

For one in-area branch per chain, reads its newest PromoFull and joins every promotion item with
that branch's current regular price from the database. Prints, per chain and reward type, sample
rows with every field that could carry the deal: description, min quantity, discounted price
(promotion and item level), discount rate, price per measure, regular price, club label.

For Kaggle chains it also prints the raw columns and a raw 'groups' value, since the CSV nests
promotion items there.

Writes out/promos/report.md.
"""

from __future__ import annotations

import os
import sys
from collections import Counter, defaultdict
from datetime import UTC, datetime
from pathlib import Path

from israeli_prices.gtin import to_gtin14

from sft.chains import CHAINS
from sft.db import connect
from sft.sources import fill_file_columns, kaggle_api, kaggle_csv, norm_code

OUT = Path(os.environ.get("OUT_DIR", "out/promos"))
SAMPLES_PER_TYPE = 8


def regular_prices(conn, store_pk: int) -> dict[str, float]:
    rows = conn.execute(
        "select p.item_key, h.price_agorot / 100.0 from price_history h"
        " join product p using (product_id) where h.store_pk = %s and h.valid_to is null",
        (store_pk,),
    ).fetchall()
    return {k: float(v) for k, v in rows}


def key_for(chain, code: str) -> str:
    code = (code or "").strip()
    return to_gtin14(code) or f"{chain.key}:{code}"


def direct_rows(chain, branch: str):
    import israeli_prices as ilp

    pf = ilp.get_promos(chain.ip_slug, store_id=branch)
    for p in pf.promotions:
        for it in p.items or [None]:
            yield {
                "promotion_id": p.promotion_id,
                "description": p.description,
                "club_id": p.club_id,
                "is_coupon": p.is_coupon,
                "start": p.start_time,
                "end": p.end_time,
                "promo_reward_type": p.reward_type,
                "promo_min_qty": p.min_qty,
                "promo_discounted_price": p.discounted_price,
                "promo_discount_rate": p.discount_rate,
                "min_purchase_amount": p.min_purchase_amount,
                "item_code": it.item_code if it else None,
                "item_reward_type": it.reward_type if it else None,
                "item_min_qty": it.min_qty if it else None,
                "item_discounted_price": it.discounted_price if it else None,
                "item_discount_rate": it.discount_rate if it else None,
                "item_price_per_measure": it.discounted_price_per_unit if it else None,
                "is_gift_item": it.is_gift_item if it else None,
                "n_items": len(p.items),
            }


def kaggle_rows(chain, branch: str, api, raw_notes: list[str]):
    df = kaggle_csv(api, chain.kaggle_file("promo_full"))
    df = fill_file_columns(df, extra=("storeid",))
    raw_notes.append(f"**{chain.name_en}** promo_full columns: {', '.join(df.columns)}")
    df["branch"] = df["storeid"].map(norm_code)
    part = df[df["branch"] == branch]
    if part.empty:
        raw_notes.append(f"{chain.name_en}: branch {branch} not in the promo file")
        return
    part = part[part["file_name"] == part["file_name"].max()]
    sample = part.iloc[0].to_dict()
    raw_notes.append(
        f"{chain.name_en} raw row: "
        + "; ".join(f"{k}={str(v)[:300]}" for k, v in sample.items() if k != "groups")
    )
    raw_notes.append(f"{chain.name_en} raw groups: `{str(sample.get('groups'))[:1500]}`")
    for r in part.to_dict(orient="records"):
        yield {
            "promotion_id": r.get("promotionid"),
            "description": r.get("promotiondescription"),
            "club_id": r.get("clubid"),
            "is_coupon": r.get("additionaliscoupon"),
            "start": r.get("promotionstartdatetime"),
            "end": r.get("promotionenddatetime"),
            "promo_min_qty": r.get("minnoofitemoffered"),
            "groups": str(r.get("groups"))[:200],
            "n_items": None,
        }


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    lines = ["# Promotions: how each chain encodes them", ""]
    lines.append(f"Generated {datetime.now(UTC).isoformat(timespec='minutes')}.")
    raw_notes: list[str] = []
    api = None
    with connect() as conn:
        for chain in CHAINS:
            pick = conn.execute(
                "select s.store_pk, s.branch_code, s.name, count(*) from store s"
                " join price_history h on h.store_pk = s.store_pk and h.valid_to is null"
                " where s.chain_key = %s and s.in_area group by 1, 2, 3 order by 4 desc limit 1",
                (chain.key,),
            ).fetchone()
            if not pick:
                lines += [f"## {chain.name_en}", "", "No in-area branch with prices.", ""]
                continue
            store_pk, branch, name, n = pick
            print(f"== {chain.name_en}: branch {branch} {name}", flush=True)
            prices = regular_prices(conn, store_pk)
            try:
                if chain.source == "direct":
                    rows = list(direct_rows(chain, branch))
                else:
                    api = api or kaggle_api()
                    rows = list(kaggle_rows(chain, branch, api, raw_notes))
            except Exception as exc:  # noqa: BLE001
                lines += [f"## {chain.name_en}", "", f"Error: {type(exc).__name__}: {exc}", ""]
                continue
            for r in rows:
                if r.get("item_code"):
                    r["regular_price"] = prices.get(key_for(chain, r["item_code"]))
            promos = {r["promotion_id"] for r in rows}
            lines += [
                f"## {chain.name_en}",
                "",
                f"Branch {branch} ({name}): {len(promos)} promotions, {len(rows)} item rows,"
                f" {n} priced items.",
                "",
                "Club labels: "
                + "; ".join(
                    f"`{k}` × {v}"
                    for k, v in Counter(
                        str(r["club_id"]) for r in {r["promotion_id"]: r for r in rows}.values()
                    ).most_common(12)
                ),
                "",
            ]
            by_type = defaultdict(list)
            for r in rows:
                t = r.get("item_reward_type") or r.get("promo_reward_type")
                by_type[str(t)].append(r)
            for t, rs in sorted(by_type.items(), key=lambda kv: -len(kv[1])):
                lines += [f"### reward type {t}: {len(rs)} item rows", ""]
                cols = [
                    "description", "promo_min_qty", "item_min_qty", "promo_discounted_price",
                    "item_discounted_price", "promo_discount_rate", "item_discount_rate",
                    "item_price_per_measure", "regular_price", "min_purchase_amount", "club_id",
                    "is_coupon", "is_gift_item", "n_items", "groups",
                ]  # fmt: skip
                cols = [c for c in cols if any(r.get(c) not in (None, "") for r in rs)]
                lines.append("| " + " | ".join(cols) + " |")
                lines.append("|" + " --- |" * len(cols))
                seen = set()
                for r in rs:
                    if r["promotion_id"] in seen:
                        continue
                    seen.add(r["promotion_id"])
                    cells = [str(r.get(c, "")).replace("|", "/")[:60] for c in cols]
                    lines.append("| " + " | ".join(cells) + " |")
                    if len(seen) >= SAMPLES_PER_TYPE:
                        break
                lines.append("")
    if raw_notes:
        lines += ["## Kaggle raw notes", ""] + [f"- {n}" for n in raw_notes]
    report = "\n".join(lines) + "\n"
    (OUT / "report.md").write_text(report, encoding="utf-8")
    print(report[:20000])
    return 0


if __name__ == "__main__":
    sys.exit(main())
