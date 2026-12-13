"""Where does the database's space go, and how much could sharing price lists save?

Many branches of a chain publish identical prices. For each chain this counts the distinct
current price lists among its in-area branches ("zones") and the rows a per-zone store would
need. Read-only, unless VACUUM_FULL=true. Writes out/storage/report.md.
"""

from __future__ import annotations

import os
import sys
from datetime import UTC, datetime
from pathlib import Path

from sft.db import connect

OUT = Path(os.environ.get("OUT_DIR", "out/storage"))


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    with connect() as conn:
        if os.environ.get("VACUUM_FULL") == "true":
            # Rewrites every table without dead rows. Locks each table while it runs.
            conn.autocommit = True
            conn.execute("vacuum (full, analyze)")
            conn.autocommit = False
        tables = conn.execute(
            """
            select c.relname, pg_size_pretty(pg_total_relation_size(c.oid)),
                   pg_size_pretty(pg_relation_size(c.oid)),
                   pg_size_pretty(pg_indexes_size(c.oid)), c.reltuples::bigint
            from pg_class c join pg_namespace n on n.oid = c.relnamespace
            where n.nspname = 'public' and c.relkind = 'r'
            order by pg_total_relation_size(c.oid) desc
            """
        ).fetchall()
        total = conn.execute(
            "select pg_size_pretty(pg_database_size(current_database()))"
        ).fetchone()[0]
        zones = conn.execute(
            """
            with lists as (
                select s.chain_key, s.store_pk, count(*) as n,
                       md5(string_agg(h.product_id || ':' || h.price_agorot, ','
                                      order by h.product_id)) as sig
                from price_history h join store s using (store_pk)
                where h.valid_to is null
                group by 1, 2
            ),
            -- prices that agree with the chain's most common price for the product
            modal as (
                select s.chain_key, h.product_id, h.price_agorot, count(*) as c,
                       sum(count(*)) over (partition by s.chain_key, h.product_id) as all_c,
                       row_number() over (partition by s.chain_key, h.product_id
                                          order by count(*) desc) as rk
                from price_history h join store s using (store_pk)
                where h.valid_to is null
                group by 1, 2, 3
            )
            select l.chain_key, count(*) as branches, sum(n) as rows,
                   count(distinct sig) as zones,
                   (select sum(c) from modal m where m.chain_key = l.chain_key and rk = 1),
                   (select count(*) from modal m where m.chain_key = l.chain_key and rk = 1),
                   (select count(*) from modal m where m.chain_key = l.chain_key)
            from lists l group by 1 order by 3 desc
            """
        ).fetchall()
        changes = conn.execute(
            """
            select s.chain_key, l.price_date, sum(l.item_count), sum(l.changed), count(*)
            from price_load l join store s using (store_pk)
            group by 1, 2 order by 1, 2
            """
        ).fetchall()
    lines = [
        "# Storage report",
        "",
        f"Generated {datetime.now(UTC).isoformat(timespec='minutes')} by"
        f" `backend/scripts/storage_report.py`. Database size: **{total}**.",
        "",
        "| Table | Total | Data | Indexes | Rows (est.) |",
        "| --- | --- | --- | --- | --- |",
    ]
    lines += [f"| {t} | {a} | {d} | {i} | {r:,} |" for t, a, d, i, r in tables]
    lines += [
        "",
        "## Shared price lists",
        "",
        "Zones: distinct current price lists among a chain's branches. Rows at modal price: rows"
        " equal to the chain's most common price for that product. Distinct (product, price):"
        " rows a store keyed by chain instead of branch would need.",
        "",
        "| Chain | Branches | Current rows | Zones | Rows at modal price | Products"
        " | Distinct (product, price) |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for chain, b, rows, z, modal_rows, products, pairs in zones:
        share = f" ({100 * modal_rows / rows:.0f}%)" if rows else ""
        lines.append(
            f"| {chain} | {b} | {rows:,} | {z} | {modal_rows:,}{share} | {products:,} | {pairs:,} |"
        )
    lines += [
        "",
        "## Loads per chain and day",
        "",
        "| Chain | Price date | Branches | Items | Changed |",
        "| --- | --- | --- | --- | --- |",
    ]
    lines += [f"| {c} | {d} | {n} | {i:,} | {ch:,} |" for c, d, i, ch, n in changes]
    report = "\n".join(lines) + "\n"
    (OUT / "report.md").write_text(report, encoding="utf-8")
    print(report)
    return 0


if __name__ == "__main__":
    sys.exit(main())
