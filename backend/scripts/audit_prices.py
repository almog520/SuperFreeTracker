"""Audit: does the database hold the prices the chains publish?

For one in-area branch per chain, reads its newest PriceFull (the same reader the loader uses)
and compares every item with the branch's current price in the database. Writes
out/price-audit/report.md.

Usage: python scripts/audit_prices.py [chain_key ...]
"""

from __future__ import annotations

import os
import sys
from datetime import UTC, datetime
from pathlib import Path

from sft.chains import CHAINS
from sft.db import connect
from sft.prices import snapshots_direct, snapshots_kaggle
from sft.sources import kaggle_api

OUT = Path(os.environ.get("OUT_DIR", "out/price-audit"))


def main(argv: list[str]) -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    wanted = set(argv)
    lines = ["# Price audit: newest raw PriceFull vs the database", ""]
    lines.append(f"Generated {datetime.now(UTC).isoformat(timespec='minutes')}.")
    lines += [
        "",
        "| chain | branch | file | db price date | items in file | in db | same price"
        " | different | missing in db | samples of differences (item: file / db, agorot) |",
        "|" + " --- |" * 10,
    ]
    api = None
    with connect() as conn:
        for chain in CHAINS:
            if wanted and chain.key not in wanted:
                continue
            pick = conn.execute(
                "select s.store_pk, s.branch_code, max(l.price_date) from store s"
                " join price_load l on l.store_pk = s.store_pk"
                " where s.chain_key = %s and s.in_area and s.is_active"
                " group by 1, 2 order by count(*) desc, 1 limit 1",
                (chain.key,),
            ).fetchone()
            if not pick:
                continue
            store_pk, branch, db_date = pick
            print(f"== {chain.key} branch {branch}", flush=True)
            try:
                if chain.source == "direct":
                    snaps = list(snapshots_direct(chain, {branch}))
                else:
                    api = api or kaggle_api()
                    snaps = list(snapshots_kaggle(chain, {branch}, api))
            except Exception as exc:  # noqa: BLE001
                lines.append(f"| {chain.key} | {branch} | error: {exc} |")
                continue
            snap = next((s for s in snaps if not isinstance(s, Exception)), None)
            if snap is None:
                lines.append(f"| {chain.key} | {branch} | {snaps[:1]} |")
                continue
            db = dict(
                conn.execute(
                    "select p.item_key, h.price_agorot from price_history h"
                    " join product p using (product_id)"
                    " where h.store_pk = %s and h.valid_to is null",
                    (store_pk,),
                ).fetchall()
            )
            file_prices = {ln.product.item_key: ln.price for ln in snap.lines}
            same = diff = missing = 0
            samples = []
            for key, price in file_prices.items():
                if key not in db:
                    missing += 1
                elif db[key] == price:
                    same += 1
                else:
                    diff += 1
                    if len(samples) < 5:
                        samples.append(f"{key}: {price} / {db[key]}")
            lines.append(
                f"| {chain.key} | {branch} | {snap.source_file} ({snap.price_date}) | {db_date}"
                f" | {len(file_prices)} | {len(db)} | {same} | {diff} | {missing}"
                f" | {'; '.join(samples)} |"
            )
    (OUT / "report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
