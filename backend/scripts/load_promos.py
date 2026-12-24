"""Milestone 6: load today's promotions and clubs for every in-area branch.

For each chain: read the newest PromoFull of each active in-area branch (direct, or from Kaggle
for geo-blocked chains), save its promotions, and link them to the branch. Then compare, per
chain, regular prices with the best price for everyone and for a shopper in every public club.
Writes out/promos/report.md. CHAINS=shufersal,victory limits the run to some chains.
"""

from __future__ import annotations

import os
import sys
import time
from collections import defaultdict
from datetime import UTC, date, datetime
from pathlib import Path

from sft.chains import BY_KEY, CHAINS, failed_chains
from sft.db import alive, connect
from sft.migrate import migrate
from sft.promo_db import StalePromos, cleanup, save_store_promos
from sft.promos import snapshots_direct, snapshots_kaggle
from sft.sources import kaggle_api

OUT = Path(os.environ.get("OUT_DIR", "out/promos"))


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    only = set(filter(None, os.environ.get("CHAINS", "").split(",")))
    api = None
    stats: dict[str, dict] = {}
    with connect() as conn:
        migrate(conn)
        by_chain: dict[str, dict[str, int]] = defaultdict(dict)
        for chain_key, code, pk in conn.execute(
            "select chain_key, branch_code, store_pk from store where in_area and is_active"
        ):
            by_chain[chain_key][code] = pk

        for chain in CHAINS:
            if only and chain.key not in only:
                continue
            codes = by_chain.get(chain.key, {})
            st = stats[chain.key] = defaultdict(int, name=chain.name_en, errors=[], dates=set())
            st["branches"] = len(codes)
            if not codes:
                continue
            started = time.time()
            print(f"== {chain.name_en}: {len(codes)} branches ({chain.source})", flush=True)
            try:
                if chain.source == "direct":
                    snaps = snapshots_direct(chain, set(codes))
                else:
                    api = api or kaggle_api()
                    snaps = snapshots_kaggle(chain, set(codes), api)
                for snap in snaps:
                    if isinstance(snap, Exception):
                        st["errors"].append(str(snap))
                        st["unlisted"] += isinstance(snap, LookupError)  # not published yet
                        continue
                    conn = alive(conn)  # a big Kaggle download leaves it idle for minutes
                    try:
                        r = save_store_promos(
                            conn, chain, codes[snap.branch_code], snap.day, snap.promos,
                            snap.source_file,
                        )  # fmt: skip
                    except StalePromos as exc:
                        st["errors"].append(str(exc))
                        continue
                    st["loaded"] += 1
                    st["dates"].add(snap.day.isoformat())
                    st["unknown_sample"] = st["unknown_sample"] or r.pop("unknown_sample")
                    for k, v in r.items():
                        if k != "unknown_sample":
                            st[k] += v
            except Exception as exc:  # noqa: BLE001 - a whole chain failing is reported, not fatal
                conn.rollback()
                st["errors"].append(f"chain failed: {type(exc).__name__}: {exc}"[:400])
            st["seconds"] = round(time.time() - started)
            print(f"   loaded {st['loaded']}/{len(codes)}, errors {len(st['errors'])}", flush=True)

        removed = cleanup(conn, date.today())
        conn.commit()
        conn.autocommit = True  # vacuum cannot run in a transaction
        conn.execute("vacuum (analyze) promotion, promotion_item, promotion_store")
        conn.autocommit = False
        savings = compare(conn, [c for c in CHAINS if c.key in stats])
        clubs = conn.execute(
            "select c.chain_key, c.club_type, c.label, c.name_en, c.is_public,"
            " (select count(*) from promotion p where c.club_id = any(p.club_any))"
            " from club c order by 1, 2, 3"
        ).fetchall()
        sizes = conn.execute(
            "select (select count(*) from promotion), (select count(*) from promotion_item),"
            " (select count(*) from promotion_store),"
            " pg_size_pretty(pg_database_size(current_database()))"
        ).fetchone()

    report = render(stats, savings, clubs, sizes, removed)
    (OUT / "report.md").write_text(report, encoding="utf-8")
    print(report)
    for key in stats:
        chain = BY_KEY[key]
        if chain.known_issue and stats[key]["branches"] and not stats[key]["loaded"]:
            print(
                f"::warning::{chain.name_en}: no promotions loaded (known issue: {chain.known_issue})"
            )
    dead = failed_chains(stats)
    if dead:
        print(f"::error::No promotions loaded for: {', '.join(dead)}")
        return 1
    return 0


def compare(conn, chains) -> list[tuple]:
    """For the branch with most promotions in each chain: items with a deal, for everyone and
    for a shopper in all public clubs, and the average saving."""
    out = []
    for chain in chains:
        pick = conn.execute(
            "select s.store_pk, s.branch_code, s.name from store s"
            " join promotion_store ps using (store_pk) where s.chain_key = %s"
            " group by 1, 2, 3 order by count(*) desc limit 1",
            (chain.key,),
        ).fetchone()
        if not pick:
            continue
        store_pk, code, name = pick
        clubs = [
            r[0]
            for r in conn.execute(
                "select club_id from club where chain_key = %s and is_public", (chain.key,)
            )
        ]
        row = [chain.name_en, f"{code} {name or ''}".strip()]
        for cl in ([], clubs):
            n, items, pct = conn.execute(
                "select count(*), count(*) filter (where effective_agorot < regular_agorot),"
                " avg(100.0 * (regular_agorot - effective_agorot) / regular_agorot)"
                "   filter (where effective_agorot < regular_agorot)"
                " from effective_prices(%s, %s, 1000000)",
                (store_pk, cl),
            ).fetchone()
            row += [n, items, round(pct or 0, 1)]
        out.append(tuple(row))
    return out


def render(stats, savings, clubs, sizes, removed) -> str:
    promos, items, links, db_size = sizes
    lines = [
        "# Promotion load",
        "",
        f"Generated {datetime.now(UTC).isoformat(timespec='minutes')} by"
        " `backend/scripts/load_promos.py`.",
        "",
        f"Database: {promos:,} promotions, {items:,} promotion items, {links:,} branch links,"
        f" {db_size}. Removed {removed:,} ended promotions.",
        "",
        "| Chain | Branches loaded | File date(s) | Promotions | Priced | Club only"
        " | Items written | Unknown items | Errors | Seconds |",
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for s in stats.values():
        lines.append(
            f"| {s['name']} | {s['loaded']}/{s['branches']} | {', '.join(sorted(s['dates']))} |"
            f" {s['promotions']:,} | {s['priced']:,} | {s['club_only']:,} | {s['items']:,} |"
            f" {s['unknown_items']:,} | {len(s['errors'])} | {s.get('seconds', 0)} |"
        )
    lines += [
        "",
        "Promotions are counted per branch (a chain-wide deal counts once per branch). Unknown"
        " items are promotion items with no price at any branch yet; they are skipped. Items"
        " written: promotion items new or changed since the last load.",
        "",
        "## Deals at one branch per chain",
        "",
        "Items with a deal cheaper than the regular price, for any shopper and for a shopper in"
        " every public club of the chain (basket minimums ignored).",
        "",
        "| Chain | Branch | Items | With deal, everyone | Avg saving % | With deal, clubs"
        " | Avg saving % |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for name, branch, n, a, pa, _, b, pb in savings:
        lines.append(f"| {name} | {branch} | {n:,} | {a:,} | {pa} | {b:,} | {pb} |")
    lines += ["", "## Clubs found", "", "| Chain | Type | Label | Name | Public | Promotions |"]
    lines.append("| --- | --- | --- | --- | --- | --- |")
    kinds = {1: "club", 2: "credit card"}
    for chain_key, t, label, name, public, n in clubs:
        lines.append(
            f"| {chain_key} | {kinds[t]} | {label} | {name} | {'yes' if public else 'no'} | {n:,} |"
        )
    samples = [(s["name"], s["unknown_sample"]) for s in stats.values() if s["unknown_sample"]]
    if samples:
        lines += ["", "## Sample unknown item keys (one branch per chain)", ""]
        lines += [f"- **{name}**: {', '.join(f'`{k}`' for k in ks)}" for name, ks in samples]
    errors = [(s["name"], e) for s in stats.values() for e in s["errors"]]
    if errors:
        lines += ["", "## Errors", ""]
        lines += [f"- **{name}**: {e}" for name, e in errors[:60]]
        if len(errors) > 60:
            lines.append(f"- … and {len(errors) - 60} more")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    sys.exit(main())
