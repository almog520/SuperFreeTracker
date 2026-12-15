"""Receipt scanning, phase 0: how well can Gemini read real receipts?

Reads every image in a folder with Gemini, writes one JSON file per receipt next to a short
report, and checks each receipt against itself (do the lines add up to the printed total?).
Matching the lines to our products is a separate step (match_sql), so this can run where the
database is not reachable.

Receipts hold personal data: keep the images and the output OUT of this repository.

    GEMINI_API_KEY=... python scripts/receipts_phase0.py IMAGES_DIR OUT_DIR
    python scripts/receipts_phase0.py --list-models

The model is GEMINI_MODEL (default: gemini-flash-latest).
"""

from __future__ import annotations

import argparse
import base64
import json
import mimetypes
import os
import sys
import time
import urllib.error
import urllib.request
from decimal import Decimal
from pathlib import Path

API = "https://generativelanguage.googleapis.com/v1beta"
MODEL = os.environ.get("GEMINI_MODEL", "gemini-flash-latest")

PROMPT = """\
This is a photo or screenshot of an Israeli supermarket receipt (Hebrew, right to left).
Read it and return JSON in the given schema. Rules:
- One entry in "lines" per printed line that changes the amount paid, top to bottom.
- An item can take two printed lines: the name line, then a "qty x unit price" or
  "weight kg x price per kg" line. Return it ONCE, with qty or weight_kg and unit_price filled.
- "code" is the number printed with the item: a 13-digit barcode, or a short internal code
  (weighed produce, chain products). Copy it digit by digit; "" if none is printed.
- Discount lines (negative amounts, often marked * or with the words הנחה / מבצע / מועדון)
  are kind "discount", with a negative amount. They belong to the item above them.
- Deposits (פיקדון) are kind "deposit". Anything else that changes the sum is kind "other".
- Do NOT return subtotals, the total, payments, card details, VAT or club summary lines.
- The image may be several screenshots stitched together, so sections can repeat.
  Return each purchased line only once.
- "total" is the amount to pay (לתשלום / סה"כ), "item_count" the printed number of items
  (פריטים) if any. Dates as YYYY-MM-DD, time as HH:MM.
- Write names exactly as printed, in Hebrew. Use null for anything you cannot read.
"""

SCHEMA = {
    "type": "OBJECT",
    "properties": {
        "chain": {"type": "STRING", "nullable": True},
        "branch": {"type": "STRING", "nullable": True},
        "date": {"type": "STRING", "nullable": True},
        "time": {"type": "STRING", "nullable": True},
        "total": {"type": "NUMBER", "nullable": True},
        "item_count": {"type": "INTEGER", "nullable": True},
        "lines": {
            "type": "ARRAY",
            "items": {
                "type": "OBJECT",
                "properties": {
                    "kind": {"type": "STRING", "enum": ["item", "discount", "deposit", "other"]},
                    "code": {"type": "STRING"},
                    "name": {"type": "STRING"},
                    "qty": {"type": "NUMBER", "nullable": True},
                    "weight_kg": {"type": "NUMBER", "nullable": True},
                    "unit_price": {"type": "NUMBER", "nullable": True},
                    "amount": {"type": "NUMBER"},
                },
                "required": ["kind", "code", "name", "amount"],
            },
        },
    },
    "required": ["lines"],
}


def _request(url: str, body: dict | None = None) -> dict:
    key = os.environ.get("GEMINI_API_KEY", "")
    headers = {"content-type": "application/json"}
    if key:
        headers["x-goog-api-key"] = key
    data = None if body is None else json.dumps(body).encode()
    req = urllib.request.Request(url, data=data, headers=headers)
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            detail = e.read().decode(errors="replace")[:500]
            if e.code in (429, 500, 503) and attempt < 3:
                time.sleep(15 * (attempt + 1))
                continue
            raise SystemExit(f"Gemini HTTP {e.code}: {detail}") from None
    raise AssertionError("unreachable")


def list_models() -> None:
    for m in _request(f"{API}/models?pageSize=200").get("models", []):
        if "generateContent" in m.get("supportedGenerationMethods", []):
            print(m["name"].removeprefix("models/"), "-", m.get("displayName", ""))


def read_receipt(path: Path) -> tuple[dict, dict]:
    """Returns (receipt, usage)."""
    mime = mimetypes.guess_type(path.name)[0] or "image/jpeg"
    body = {
        "contents": [
            {
                "parts": [
                    {
                        "inline_data": {
                            "mime_type": mime,
                            "data": base64.b64encode(path.read_bytes()).decode(),
                        }
                    },
                    {"text": PROMPT},
                ]
            }
        ],
        "generationConfig": {
            "temperature": 0,
            "responseMimeType": "application/json",
            "responseSchema": SCHEMA,
        },
    }
    out = _request(f"{API}/models/{MODEL}:generateContent", body)
    text = out["candidates"][0]["content"]["parts"][0]["text"]
    return json.loads(text), out.get("usageMetadata", {})


def check(receipt: dict) -> dict:
    """Self-checks that need no database."""
    lines = receipt.get("lines") or []
    total = receipt.get("total")
    summed = sum(Decimal(str(line.get("amount") or 0)) for line in lines)
    items = [line for line in lines if line.get("kind") == "item"]
    with_barcode = [i for i in items if len(i.get("code") or "") >= 12]
    with_short = [i for i in items if 0 < len(i.get("code") or "") < 12]
    math_bad = []
    for i in items:
        n = i.get("weight_kg") or i.get("qty")
        if n and i.get("unit_price") is not None:
            expect = Decimal(str(n)) * Decimal(str(i["unit_price"]))
            if abs(expect - Decimal(str(i["amount"]))) > Decimal("0.02"):
                math_bad.append(i.get("name"))
    return {
        "lines": len(lines),
        "items": len(items),
        "discounts": sum(1 for line in lines if line.get("kind") == "discount"),
        "barcode": len(with_barcode),
        "short_code": len(with_short),
        "no_code": len(items) - len(with_barcode) - len(with_short),
        "sum_of_lines": float(summed),
        "total": total,
        "adds_up": total is not None and abs(summed - Decimal(str(total))) <= Decimal("0.05"),
        "qty_x_price_mismatch": math_bad,
        "printed_item_count": receipt.get("item_count"),
    }


def match_sql(receipts: dict[str, dict], chain_key: str | None = None) -> str:
    """One SQL query that matches every coded item line to our products: by GTIN for
    barcodes, by '<chain>:<code>' for short codes. Run it wherever the database is."""
    rows = []
    for name, r in receipts.items():
        for n, line in enumerate(r.get("lines") or []):
            if line.get("kind") != "item":
                continue
            code = "".join(ch for ch in (line.get("code") or "") if ch.isdigit())
            nm = (line.get("name") or "").replace("'", "''")
            rows.append(f"('{name}', {n}, '{code}', '{nm}')")
    values = ",\n  ".join(rows)
    chain = f"'{chain_key}'" if chain_key else "null"
    return f"""with line(receipt, n, code, name) as (values
  {values}
)
select l.receipt, l.n, l.code, l.name,
       coalesce(pg.name_he, pc.name_he) as matched_name,
       case when pg.product_id is not null then 'barcode'
            when pc.product_id is not null then 'chain code' else 'unmatched' end as how
from line l
left join product pg on length(l.code) >= 12 and pg.gtin = lpad(l.code, 14, '0')
left join product pc on pg.product_id is null and l.code <> ''
     and pc.item_key = {chain} || ':' || ltrim(l.code, '0')
order by 1, 2"""


def main() -> None:
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    ap.add_argument("images", nargs="?", type=Path)
    ap.add_argument("out", nargs="?", type=Path)
    ap.add_argument("--list-models", action="store_true")
    args = ap.parse_args()
    if args.list_models:
        list_models()
        return
    if not args.images or not args.out:
        ap.error("IMAGES_DIR and OUT_DIR are required")
    args.out.mkdir(parents=True, exist_ok=True)
    report, tokens = {}, 0
    for path in sorted(args.images.iterdir()):
        if path.suffix.lower() not in {".jpg", ".jpeg", ".png", ".webp"}:
            continue
        print(f"reading {path.name} ...", file=sys.stderr)
        t0 = time.monotonic()
        receipt, usage = read_receipt(path)
        (args.out / f"{path.stem}.json").write_text(
            json.dumps(receipt, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        report[path.stem] = check(receipt) | {
            "chain": receipt.get("chain"),
            "date": receipt.get("date"),
            "seconds": round(time.monotonic() - t0, 1),
            "tokens": usage.get("totalTokenCount"),
        }
        tokens += usage.get("totalTokenCount") or 0
    (args.out / "report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(json.dumps(report, ensure_ascii=False, indent=2))
    print(f"model {MODEL}, {tokens} tokens in all", file=sys.stderr)


if __name__ == "__main__":
    main()
