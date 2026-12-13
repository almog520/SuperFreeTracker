"""Milestone 7: data checks after the daily load. Writes out/checks/report.md and exits 1 when
any check finds an error, so the scheduled workflow fails and GitHub emails the owner."""

from __future__ import annotations

import os
import sys
from datetime import UTC, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from sft.chains import CHAINS
from sft.checks import run_checks
from sft.db import connect

OUT = Path(os.environ.get("OUT_DIR", "out/checks"))


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    today = datetime.now(ZoneInfo("Asia/Jerusalem")).date()
    with connect() as conn:
        findings = run_checks(conn, today)
        latest = dict(
            conn.execute(
                "select s.chain_key, max(l.price_date)::text from price_load l"
                " join store s using (store_pk) where s.in_area group by 1"
            ).fetchall()
        )
    names = {c.key: c.name_en for c in CHAINS} | {"": "Database"}
    errors = [f for f in findings if f.level == "error"]
    lines = [
        "# Data checks",
        "",
        f"Generated {datetime.now(UTC).isoformat(timespec='minutes')} for {today} (Israel) by"
        " `backend/scripts/check_data.py`. Limits are in `backend/src/sft/checks.py`.",
        "",
        f"**{len(errors)} errors, {len(findings) - len(errors)} warnings.**",
        "",
        "| Chain | Newest prices | Errors | Warnings |",
        "| --- | --- | --- | --- |",
    ]
    for c in CHAINS:
        mine = [f for f in findings if f.chain == c.key]
        n_err = sum(f.level == "error" for f in mine)
        lines.append(f"| {c.name_en} | {latest.get(c.key, '-')} | {n_err} | {len(mine) - n_err} |")
    for level in ("error", "warning"):
        chosen = [f for f in findings if f.level == level]
        if chosen:
            lines += ["", f"## {level.capitalize()}s", ""]
            lines += [f"- **{names[f.chain]}**: {f.message}" for f in chosen]
    report = "\n".join(lines) + "\n"
    (OUT / "report.md").write_text(report, encoding="utf-8")
    print(report)
    for f in errors:
        print(f"::error::{names[f.chain]}: {f.message}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
