"""Milestone 8: build price history from the Kaggle versions still served (about 10 days).

Each Kaggle version holds one to three days of PriceFull files per branch. For each chain, this
replays every version oldest first, one snapshot per branch and day, through the same SCD type 2
merge as the daily load.

The merge refuses a day older than the newest one loaded for a branch. So on a database that
already has today's prices, set RESET=true: it first deletes the chain's in-area price history
and load log (products are kept) as soon as its first Kaggle snapshot has been read, then
replays; a chain with no Kaggle files keeps its history. The next daily run adds today again.

Env: CHAINS (one or more chain keys, default all), VERSIONS (e.g. "740-749", default all
served), RESET ("true" to clear first), MAX_DB_MB (stop when the database grows past it).
Writes out/backfill/report-<chains>.md.
"""

from __future__ import annotations

import os
import sys
import time
from collections import defaultdict
from datetime import UTC, datetime
from pathlib import Path

from sft.chains import CHAINS
from sft.checks import DB_WARN_MB
from sft.db import connect
from sft.merge import StaleSnapshot
from sft.migrate import migrate
from sft.prices import load_snapshot, snapshots_kaggle
from sft.sources import kaggle_api, kaggle_versions

OUT = Path(os.environ.get("OUT_DIR", "out/backfill"))
MAX_DB_MB = int(os.environ.get("MAX_DB_MB", DB_WARN_MB))


def parse_versions(text: str, served: list[int]) -> list[int]:
    if not text.strip():
        return served
    lo, _, hi = text.partition("-")
    wanted = set(range(int(lo), int(hi or lo) + 1))
    return [v for v in served if v in wanted]


def clear_history(conn, store_pks: list[int]) -> None:
    with conn.transaction():
        conn.execute("delete from price_history where store_pk = any(%s)", (store_pks,))
        conn.execute("delete from price_load where store_pk = any(%s)", (store_pks,))
        conn.execute("delete from price_hold where store_pk = any(%s)", (store_pks,))
    conn.commit()


def db_mb(conn) -> int:
    return conn.execute("select pg_database_size(current_database()) / 1048576").fetchone()[0]


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    only = set(filter(None, os.environ.get("CHAINS", "").split(",")))
    chains = [c for c in CHAINS if not only or c.key in only]
    reset = os.environ.get("RESET") == "true"
    api = kaggle_api()
    versions = parse_versions(os.environ.get("VERSIONS", ""), kaggle_versions(api))
    print(f"versions {versions}, chains {[c.key for c in chains]}, reset {reset}", flush=True)

    rows = []  # (chain, version, day, branches, items, inserted, changed, removed)
    notes: list[str] = []
    stopped = None
    with connect() as conn:
        migrate(conn)
        mb_before = db_mb(conn)
        for chain in chains:
            stores = dict(
                conn.execute(
                    "select branch_code, store_pk from store"
                    " where chain_key = %s and in_area and is_active",
                    (chain.key,),
                ).fetchall()
            )
            if not stores:
                continue
            pending_reset = reset
            done = {
                (pk, d, f)
                for pk, d, f in conn.execute(
                    "select store_pk, price_date, source_file from price_load"
                    " where store_pk = any(%s)",
                    (list(stores.values()),),
                )
            }
            for version in versions:
                if stopped:
                    break
                started = time.time()
                per_day = defaultdict(lambda: defaultdict(int))
                try:
                    for snap in snapshots_kaggle(chain, set(stores), api, version, all_days=True):
                        if isinstance(snap, Exception):
                            notes.append(f"{chain.name_en} v{version}: {snap}"[:300])
                            continue
                        if pending_reset:
                            # Only now: a chain with no Kaggle files keeps its history.
                            clear_history(conn, list(stores.values()))
                            done.clear()
                            pending_reset = False
                            notes.append(f"{chain.name_en}: cleared history of {len(stores)}"
                                         " branches before replaying")  # fmt: skip
                        pk = stores[snap.branch_code]
                        st = per_day[snap.price_date]
                        if (pk, snap.price_date, snap.source_file) in done:
                            st["already"] += 1
                            continue
                        try:
                            r = load_snapshot(conn, pk, snap)
                        except StaleSnapshot:
                            st["stale"] += 1
                            continue
                        if r.held:
                            notes.append(f"{chain.name_en} v{version}: branch {snap.branch_code}"
                                         f" {snap.price_date}: short list held back")  # fmt: skip
                            continue
                        done.add((pk, snap.price_date, snap.source_file))
                        st["branches"] += 1
                        st["items"] += len(snap.lines)
                        st["inserted"] += r.inserted
                        st["changed"] += r.changed
                        st["removed"] += r.removed
                except Exception as exc:  # noqa: BLE001 - a missing version file is reported
                    conn.rollback()
                    notes.append(f"{chain.name_en} v{version}: {type(exc).__name__}: {exc}"[:300])
                for day, st in sorted(per_day.items()):
                    rows.append((chain.name_en, version, day, st))
                mb = db_mb(conn)
                print(
                    f"{chain.key} v{version}: {sum(s['branches'] for s in per_day.values())}"
                    f" snapshots, {round(time.time() - started)} s, db {mb} MB",
                    flush=True,
                )
                if mb > MAX_DB_MB:
                    stopped = f"stopped: database is {mb} MB, over MAX_DB_MB={MAX_DB_MB}"
        mb_after = db_mb(conn)

    name = "-".join(c.key for c in chains) if only else "all"
    report = render(rows, notes, versions, mb_before, mb_after, stopped, reset)
    (OUT / f"report-{name}.md").write_text(report, encoding="utf-8")
    print(report)
    if stopped:
        print(f"::error::{stopped}")
        return 1
    return 0


def render(rows, notes, versions, mb_before, mb_after, stopped, reset) -> str:
    lines = [
        "# Price backfill",
        "",
        f"Generated {datetime.now(UTC).isoformat(timespec='minutes')} by"
        f" `backend/scripts/backfill_prices.py`. Versions {versions[0] if versions else '-'}"
        f" to {versions[-1] if versions else '-'}{', after clearing history' if reset else ''}."
        f" Database {mb_before} MB before, {mb_after} MB after.",
        "",
    ]
    if stopped:
        lines += [f"**{stopped}**", ""]
    lines += [
        "| Chain | Version | Day | Branches | Items | New rows | Changed | Removed | Already"
        " loaded | Older than loaded |",
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for chain, version, day, st in rows:
        lines.append(
            f"| {chain} | {version} | {day} | {st['branches']} | {st['items']:,} |"
            f" {st['inserted']:,} | {st['changed']:,} | {st['removed']:,} | {st['already']} |"
            f" {st['stale']} |"
        )
    if notes:
        lines += ["", "## Notes", ""] + [f"- {n}" for n in notes[:80]]
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    sys.exit(main())
