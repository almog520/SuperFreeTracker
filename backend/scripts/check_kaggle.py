"""Milestone 2: inspect the Kaggle backfill dataset erlichsefi/israeli-supermarkets-2024.

Answers, with evidence:
  - how many versions exist and the date range they cover
  - the dataset's licence and total size
  - the files in the newest version (names, sizes, grouped by chain and file type)
  - whether an OLD version can still be listed and downloaded

Needs KAGGLE_USERNAME and KAGGLE_KEY in the environment (GitHub secrets).
Writes out/kaggle/summary.json and out/kaggle/report.md.
"""

from __future__ import annotations

import json
import os
import re
import sys
import tempfile
from collections import defaultdict
from datetime import UTC, datetime
from pathlib import Path

DATASET = "erlichsefi/israeli-supermarkets-2024"
OWNER, SLUG = DATASET.split("/")
OUT = Path(os.environ.get("OUT_DIR", "out/kaggle"))


def human(n: int | None) -> str:
    if n is None:
        return "?"
    size = float(n)
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if size < 1024 or unit == "TB":
            return f"{size:.1f} {unit}"
        size /= 1024
    return f"{size:.1f} TB"


def iso(d) -> str | None:
    if d is None:
        return None
    return d.isoformat() if isinstance(d, datetime) else str(d)


def list_all_files(api, ref: str) -> list:
    files, token = [], None
    while True:
        resp = api.dataset_list_files(ref, page_token=token, page_size=200)
        if getattr(resp, "error_message", None):
            raise RuntimeError(resp.error_message)
        files.extend(resp.dataset_files or [])
        token = getattr(resp, "next_page_token", None)
        if not token:
            return files


def classify(name: str) -> tuple[str, str]:
    """Split a dataset file name into (file kind, chain) as best we can."""
    tokens = [t for t in re.split(r"[_\-./]+", name.lower()) if t]
    joined = "".join(tokens)
    kind = next(
        (k for k in ("promofull", "pricefull", "promo", "price", "store") if k in joined), "other"
    )
    noise = {"price", "promo", "full", "file", "files", "store", "stores", "csv", "json", "parquet"}
    chain = "_".join(t for t in tokens if t not in noise)
    return kind, chain or "?"


def main() -> int:
    from kaggle.api.kaggle_api_extended import KaggleApi
    from kagglesdk.datasets.types.dataset_api_service import ApiGetDatasetRequest

    api = KaggleApi()
    api.authenticate()
    OUT.mkdir(parents=True, exist_ok=True)
    summary: dict = {"dataset": DATASET, "checked_at": datetime.now(UTC).isoformat()}

    # 1. Dataset record: licence, size, versions.
    with api.build_kaggle_client() as k:
        req = ApiGetDatasetRequest()
        req.owner_slug, req.dataset_slug = OWNER, SLUG
        ds = k.datasets.dataset_api_client.get_dataset(req)
    versions = sorted(
        (
            {
                "number": v.version_number,
                "created": iso(v.creation_date),
                "notes": (v.version_notes or "")[:200],
                "status": getattr(v, "status", None),
            }
            for v in (ds.versions or [])
            if v is not None
        ),
        key=lambda v: v["number"],
    )
    summary.update(
        title=ds.title,
        license=getattr(ds, "license_name", None),
        total_bytes=getattr(ds, "total_bytes", None),
        last_updated=iso(getattr(ds, "last_updated", None)),
        current_version=getattr(ds, "current_version_number", None),
        version_count=len(versions),
        first_version=versions[0] if versions else None,
        last_version=versions[-1] if versions else None,
        versions=versions,
    )

    # 2. Files in the newest version.
    files = list_all_files(api, DATASET)
    rows = [{"name": f.name, "bytes": f.total_bytes} for f in files]
    by_kind: dict[str, int] = defaultdict(int)
    by_chain: dict[str, int] = defaultdict(int)
    for r in rows:
        kind, chain = classify(r["name"])
        by_kind[kind] += r["bytes"] or 0
        by_chain[chain] += r["bytes"] or 0
    summary.update(
        latest_files=sorted(rows, key=lambda r: r["name"]),
        latest_file_count=len(rows),
        latest_bytes=sum(r["bytes"] or 0 for r in rows),
        latest_bytes_by_kind=dict(by_kind),
        latest_bytes_by_chain=dict(sorted(by_chain.items(), key=lambda kv: -kv[1])),
    )

    # 3. Can an old version still be listed and downloaded?
    old_checks = []
    probe = [
        v["number"] for v in versions[:1] + versions[len(versions) // 2 : len(versions) // 2 + 1]
    ]
    for number in dict.fromkeys(probe):
        check: dict = {"version": number}
        try:
            old_files = list_all_files(api, f"{DATASET}/{number}")
            check["listed_files"] = len(old_files)
            check["bytes"] = sum(f.total_bytes or 0 for f in old_files)
            smallest = min(old_files, key=lambda f: f.total_bytes or 0) if old_files else None
            if smallest is not None:
                with tempfile.TemporaryDirectory() as tmp:
                    api.dataset_download_file(
                        f"{DATASET}/{number}", smallest.name, path=tmp, force=True
                    )
                    got = sum(p.stat().st_size for p in Path(tmp).rglob("*") if p.is_file())
                check["downloaded_file"] = smallest.name
                check["downloaded_bytes"] = got
                check["download_ok"] = got > 0
        except Exception as exc:  # noqa: BLE001 - we want the reason in the report
            check["error"] = f"{type(exc).__name__}: {exc}"[:300]
        old_checks.append(check)
    summary["old_version_checks"] = old_checks

    # 4. Sample the CSVs of one geo-blocked chain: columns, rows, date range, branches.
    summary["csv_samples"] = sample_csvs(api, [r["name"] for r in rows])

    (OUT / "summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2, default=str), encoding="utf-8"
    )
    (OUT / "report.md").write_text(render(summary), encoding="utf-8")
    print(render(summary))
    return 0


SAMPLE_PREFIX = "hazihinam/"


def sample_csvs(api, names: list[str]) -> list[dict]:
    import pandas as pd

    out = []
    for name in sorted(n for n in names if n.startswith(SAMPLE_PREFIX) and n.endswith(".csv")):
        info: dict = {"file": name}
        try:
            with tempfile.TemporaryDirectory() as tmp:
                api.dataset_download_file(DATASET, name, path=tmp, force=True, unzip=True)
                path = next(p for p in Path(tmp).rglob("*") if p.is_file())
                df = pd.read_csv(path, low_memory=False)
            info["rows"] = len(df)
            info["columns"] = list(df.columns)
            info["head"] = df.head(3).astype(str).to_dict(orient="records")
            for col in df.columns:
                low = col.lower()
                if any(k in low for k in ("date", "time", "file_name")) and df[col].notna().any():
                    vals = df[col].dropna().astype(str)
                    info.setdefault("ranges", {})[col] = [vals.min(), vals.max(), vals.nunique()]
                if low in ("storeid", "store_id", "storeid_x") and df[col].notna().any():
                    info["distinct_stores"] = int(df[col].nunique())
        except Exception as exc:  # noqa: BLE001
            info["error"] = f"{type(exc).__name__}: {exc}"[:300]
        out.append(info)
    return out


def render(s: dict) -> str:
    lines = [
        f"# Kaggle check: {s['dataset']}",
        "",
        f"Checked {s['checked_at']} by `backend/scripts/check_kaggle.py`.",
        "",
        "| Fact | Value |",
        "| --- | --- |",
        f"| Title | {s.get('title')} |",
        f"| Licence | {s.get('license')} |",
        f"| Versions | {s.get('version_count')} (current: {s.get('current_version')}) |",
        f"| First version | {s['first_version']['number']} on {s['first_version']['created']} |"
        if s.get("first_version")
        else "| First version | ? |",
        f"| Last version | {s['last_version']['number']} on {s['last_version']['created']} |"
        if s.get("last_version")
        else "| Last version | ? |",
        f"| Newest version size | {human(s.get('latest_bytes'))} in {s.get('latest_file_count')} files |",
        "",
        "## Old versions",
        "",
        "| Version | Files listed | Size | Download test |",
        "| --- | --- | --- | --- |",
    ]
    for c in s.get("old_version_checks", []):
        test = (
            f"ok: {c.get('downloaded_file')} ({human(c.get('downloaded_bytes'))})"
            if c.get("download_ok")
            else c.get("error", "failed")
        )
        lines.append(
            f"| {c['version']} | {c.get('listed_files', '?')} | {human(c.get('bytes'))} | {test} |"
        )
    lines += ["", "## Newest version: size by file kind", "", "| Kind | Size |", "| --- | --- |"]
    for kind, b in sorted(s.get("latest_bytes_by_kind", {}).items(), key=lambda kv: -kv[1]):
        lines.append(f"| {kind} | {human(b)} |")
    lines += [
        "",
        "## Newest version: size by chain (top 40)",
        "",
        "| Chain | Size |",
        "| --- |---|",
    ]
    for chain, b in list(s.get("latest_bytes_by_chain", {}).items())[:40]:
        lines.append(f"| {chain} | {human(b)} |")
    lines += ["", f"## CSV sample ({SAMPLE_PREFIX})", ""]
    for c in s.get("csv_samples", []):
        lines.append(f"### {c['file']}")
        if c.get("error"):
            lines.append(f"Error: {c['error']}")
            continue
        lines.append(f"- rows: {c.get('rows')}, distinct stores: {c.get('distinct_stores')}")
        lines.append(f"- columns: {', '.join(c.get('columns', []))}")
        for col, (lo, hi, n) in c.get("ranges", {}).items():
            lines.append(f"- {col}: {lo} .. {hi} ({n} distinct)")
        lines.append("")
    lines += ["", "## Version dates (first 5, last 5)", ""]
    vs = s.get("versions", [])
    for v in (
        vs[:5] + ([{"number": "...", "created": "", "notes": ""}] if len(vs) > 10 else []) + vs[-5:]
    ):
        lines.append(f"- {v['number']}: {v['created']} {v.get('notes', '')}")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    sys.exit(main())
