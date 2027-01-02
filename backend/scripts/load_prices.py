"""Milestone 5: load today's prices for every in-area branch into price_history (SCD type 2).

For each chain: read the newest PriceFull of each active in-area branch (direct, or from Kaggle
for geo-blocked chains), upsert its products, and merge its prices. One branch failing never
stops the others. Writes out/prices/report.md.

CHAINS=shufersal,victory limits the run to some chains.
"""

from __future__ import annotations

import os
import sys
import time
from collections import defaultdict
from datetime import UTC, datetime
from pathlib import Path

from sft.chains import BY_KEY, CHAINS, failed_chains
from sft.db import alive, connect
from sft.merge import StaleSnapshot
from sft.migrate import migrate
from sft.prices import load_snapshot, snapshots_direct, snapshots_kaggle
from sft.sources import kaggle_api

OUT = Path(os.environ.get("OUT_DIR", "out/prices"))


def snapshots_for(chain, codes, api_holder):
    if chain.source == "direct":
        return snapshots_direct(chain, codes)
    if "api" not in api_holder:
        api_holder["api"] = kaggle_api()
    return snapshots_kaggle(chain, codes, api_holder["api"])


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    only = set(filter(None, os.environ.get("CHAINS", "").split(",")))
    api_holder: dict = {}
    stats: dict[str, dict] = {}

    with connect() as conn:
        migrate(conn)
        stores = conn.execute(
            "select chain_key, branch_code, store_pk from store where in_area and is_active"
        ).fetchall()
        by_chain: dict[str, dict[str, int]] = defaultdict(dict)
        for chain_key, code, pk in stores:
            by_chain[chain_key][code] = pk

        for chain in CHAINS:
            if only and chain.key not in only:
                continue
            codes = by_chain.get(chain.key, {})
            st = stats[chain.key] = defaultdict(
                int, name=chain.name_en, errors=[], held=[], dates=set()
            )
            st["branches"] = len(codes)
            if not codes:
                continue
            started = time.time()
            print(f"== {chain.name_en}: {len(codes)} branches ({chain.source})", flush=True)
            try:
                for item in snapshots_for(chain, set(codes), api_holder):
                    if isinstance(item, Exception):
                        st["errors"].append(str(item))
                        st["unlisted"] += isinstance(item, LookupError)  # not published yet
                        continue
                    conn = alive(conn)  # a big Kaggle download leaves it idle for minutes
                    try:
                        r = load_snapshot(conn, codes[item.branch_code], item)
                    except StaleSnapshot as exc:
                        st["stale"] += 1
                        st["errors"].append(str(exc))
                        continue
                    if r.held:
                        st["held"].append(
                            f"branch {item.branch_code}: {len(item.lines):,} items on"
                            f" {item.price_date}, under half the last list; previous prices kept"
                        )
                        continue
                    st["loaded"] += 1
                    st["items"] += len(item.lines)
                    st["inserted"] += r.inserted
                    st["changed"] += r.changed
                    st["removed"] += r.removed
                    st["dates"].add(item.price_date.isoformat())
            except Exception as exc:  # noqa: BLE001 - a whole chain failing is reported, not fatal
                conn.rollback()
                st["errors"].append(f"chain failed: {type(exc).__name__}: {exc}"[:400])
            st["seconds"] = round(time.time() - started)
            print(f"   loaded {st['loaded']}/{len(codes)}, errors {len(st['errors'])}", flush=True)

        sizes = conn.execute(
            "select (select count(*) from product), (select count(*) from price_history),"
            " (select count(*) from price_history where valid_to is null),"
            " pg_size_pretty(pg_database_size(current_database()))"
        ).fetchone()

    report = render(stats, sizes)
    (OUT / "report.md").write_text(report, encoding="utf-8")
    print(report)
    for key in stats:
        chain = BY_KEY[key]
        if chain.known_issue and stats[key]["branches"] and not stats[key]["loaded"]:
            print(
                f"::warning::{chain.name_en}: no prices loaded (known issue: {chain.known_issue})"
            )
    dead = failed_chains(stats)
    if dead:
        print(f"::error::No prices loaded for: {', '.join(dead)}")
        return 1
    return 0


def render(stats: dict, sizes) -> str:
    products, rows, current, db_size = sizes
    lines = [
        "# Price load",
        "",
        f"Generated {datetime.now(UTC).isoformat(timespec='minutes')} by"
        " `backend/scripts/load_prices.py`.",
        "",
        f"Database: {products:,} products, {rows:,} price rows ({current:,} current), {db_size}.",
        "",
        "| Chain | Branches loaded | Price date(s) | Items | New rows | Price changes | Removed"
        " | Errors | Seconds |",
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for s in stats.values():
        lines.append(
            f"| {s['name']} | {s['loaded']}/{s['branches']} | {', '.join(sorted(s['dates']))} |"
            f" {s['items']:,} | {s['inserted']:,} | {s['changed']:,} | {s['removed']:,} |"
            f" {len(s['errors'])} | {s.get('seconds', 0)} |"
        )
    held = [(s["name"], h) for s in stats.values() for h in s["held"]]
    if held:
        lines += ["", "## Short lists held back", ""]
        lines += [f"- **{name}**: {h}" for name, h in held]
    errors = [(s["name"], e) for s in stats.values() for e in s["errors"]]
    if errors:
        lines += ["", "## Errors", ""]
        lines += [f"- **{name}**: {e}" for name, e in errors[:60]]
        if len(errors) > 60:
            lines.append(f"- … and {len(errors) - 60} more")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    sys.exit(main())
