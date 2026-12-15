"""Receipt scanning, phase 0: how well can free OCR (Tesseract) read real receipts?

Everything runs on this machine: no paid service, no API key, the photos go nowhere.

    # 1. read the photos (needs: apt install tesseract-ocr; pip install opencv-python-headless)
    python scripts/receipts_phase0.py read IMAGES_DIR OUT_DIR
    # 2. print one SQL query that looks up every candidate code; run it on the database and
    #    save the rows as JSON (a list of {"code", "name", "price"}) to OUT_DIR/known.json
    python scripts/receipts_phase0.py sql OUT_DIR --store STORE_PK --date YYYY-MM-DD
    # 3. pick the real product for each line and write the report
    python scripts/receipts_phase0.py resolve OUT_DIR

Receipts hold personal data: keep the images and OUT_DIR out of this repository.
See sft.receipts for how the reading works.
"""

from __future__ import annotations

import argparse
import csv
import io
import json
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from sft.receipts import (  # noqa: E402
    Line,
    Row,
    Word,
    build_lines,
    code_column,
    find_total,
    line_up,
    resolve,
)

# (scale, clean-up, Tesseract page mode). Each finds digits the others miss; the vote fixes
# what any one of them gets wrong.
PASSES = [(s, m, p) for s in (1, 2, 3) for m in ("gray", "norm", "adapt") for p in (4, 6)]
IMAGE_TYPES = {".jpg", ".jpeg", ".png", ".webp"}


def _prepare(img, scale: int, mode: str):
    import cv2

    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    if scale != 1:
        g = cv2.resize(g, None, fx=scale, fy=scale, interpolation=cv2.INTER_CUBIC)
    if mode == "gray":
        return g
    # divide by the blurred image: evens out shadows and the grey of thermal paper
    flat = cv2.divide(g, cv2.GaussianBlur(g, (0, 0), 25 * scale), scale=255)
    if mode == "norm":
        return flat
    return cv2.adaptiveThreshold(
        flat, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 31 * scale | 1, 15
    )


def _tesseract_rows(image, scale: int, psm: int) -> list[Row]:
    import cv2

    with tempfile.TemporaryDirectory() as d:
        path = os.path.join(d, "in.png")
        cv2.imwrite(path, image)
        tsv = subprocess.run(
            ["tesseract", path, "-", "-l", "eng", "--psm", str(psm), "tsv"],
            capture_output=True,
            text=True,
            check=True,
        ).stdout
    lines: dict[tuple, list] = {}
    for r in csv.DictReader(io.StringIO(tsv), delimiter="\t", quoting=csv.QUOTE_NONE):
        text = (r.get("text") or "").strip()
        if r["level"] != "5" or not text:
            continue
        x, y, w, h = (int(r[k]) / scale for k in ("left", "top", "width", "height"))
        lines.setdefault((r["block_num"], r["par_num"], r["line_num"]), []).append(
            (x, y, w, h, text)
        )
    rows = []
    for words in lines.values():
        mids = sorted(y + h / 2 for _, y, _, h, _ in words)
        heights = sorted(h for *_, h, _ in words)
        rows.append(
            Row(
                mids[len(mids) // 2],
                heights[len(heights) // 2],
                [Word(x, x + w, t) for x, _, w, _, t in words],
            )
        )
    return rows


def read_receipt(path: Path) -> tuple[list[Line], float | None]:
    import cv2

    img = cv2.imread(str(path))
    if img is None:
        raise SystemExit(f"cannot open {path}")
    passes = [_tesseract_rows(_prepare(img, s, m), s, p) for s, m, p in PASSES]
    slots = line_up(passes, code_column(passes))
    lines = build_lines(slots)
    return lines, find_total(slots, lines)


def summary(lines: list[dict], total: float | None) -> dict:
    items = [d for d in lines if d["kind"] == "item"]
    summed = round(sum(d.get("amount") or 0 for d in lines), 2)
    out = {
        "items": len(items),
        "discounts": len(lines) - len(items),
        "barcodes": sum(1 for d in items if len(d.get("code") or "") >= 8),
        "short_codes": sum(1 for d in items if 0 < len(d.get("code") or "") < 8),
        "code_passes_check": sum(1 for d in items if d.get("code_ok")),
        "no_amount": sum(1 for d in items if d.get("amount") is None),
        "sum_of_lines": summed,
        "total": total,
        "adds_up": total is not None and abs(summed - total) <= 0.05,
    }
    if any("matched" in d for d in items):
        for how in ("price agrees", "product found", "unmatched"):
            out[how] = sum(1 for d in items if d.get("matched") == how)
    return out


def cmd_read(images: Path, out: Path) -> None:
    out.mkdir(parents=True, exist_ok=True)
    report = {}
    for path in sorted(images.iterdir()):
        if path.suffix.lower() not in IMAGE_TYPES:
            continue
        print(f"reading {path.name} ...", file=sys.stderr)
        t0 = time.monotonic()
        lines, total = read_receipt(path)
        data = {
            "image": path.name,
            "total": total,
            "lines": [line.__dict__ for line in lines],
        }
        (out / f"{path.stem}.json").write_text(json.dumps(data, ensure_ascii=False, indent=1))
        report[path.stem] = summary([line.as_dict() for line in lines], total) | {
            "seconds": round(time.monotonic() - t0, 1)
        }
    (out / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2))
    print(json.dumps(report, ensure_ascii=False, indent=2))


def _receipts(out: Path) -> dict[str, dict]:
    skip = {"report.json", "known.json", "resolved.json"}
    return {
        p.stem: json.loads(p.read_text()) for p in sorted(out.glob("*.json")) if p.name not in skip
    }


def candidate_sql(codes: list[str], store_pk: int, date: str) -> str:
    """Looks up candidate codes: barcodes by GTIN, short codes as the store's chain's
    internal codes. Returns code, name and the store's shelf price that day (shekels)."""
    values = ",".join(f"('{c}')" for c in codes if c.isdigit())
    return f"""with c(code) as (values {values}),
s as (select store_pk, chain_key from store where store_pk = {int(store_pk)})
select c.code, p.name_he as name,
  (select h.price_agorot / 100.0 from price_history h
    where h.product_id = p.product_id and h.store_pk = s.store_pk
      and h.valid_from <= date '{date}' and (h.valid_to is null or h.valid_to >= date '{date}')
    order by h.valid_from desc limit 1) as price
from c cross join s
join product p on (length(c.code) >= 8 and p.gtin = lpad(c.code, 14, '0'))
  or (length(c.code) < 8 and p.item_key = s.chain_key || ':' || c.code)"""


def cmd_sql(out: Path, store_pk: int, date: str) -> None:
    codes = {c for r in _receipts(out).values() for line in r["lines"] for c in line["candidates"]}
    print(candidate_sql(sorted(codes), store_pk, date))


def cmd_resolve(out: Path) -> None:
    rows = json.loads((out / "known.json").read_text())
    known = {
        r["code"]: {"name": r["name"], "price": None if r["price"] is None else float(r["price"])}
        for r in rows
    }
    report, resolved = {}, {}
    for stem, r in _receipts(out).items():
        lines = [Line(**line) for line in r["lines"]]
        resolved[stem] = resolve(lines, known)
        report[stem] = summary(resolved[stem], r["total"])
    (out / "resolved.json").write_text(json.dumps(resolved, ensure_ascii=False, indent=1))
    print(json.dumps(report, ensure_ascii=False, indent=2))


def main() -> None:
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("read")
    r.add_argument("images", type=Path)
    r.add_argument("out", type=Path)
    s = sub.add_parser("sql")
    s.add_argument("out", type=Path)
    s.add_argument("--store", type=int, required=True)
    s.add_argument("--date", required=True)
    v = sub.add_parser("resolve")
    v.add_argument("out", type=Path)
    args = ap.parse_args()
    if args.cmd == "read":
        cmd_read(args.images, args.out)
    elif args.cmd == "sql":
        cmd_sql(args.out, args.store, args.date)
    else:
        cmd_resolve(args.out)


if __name__ == "__main__":
    main()
