"""Scanned receipts (receipts phase 1), for signed-in users.

The phone reads the receipt photo itself (its own text reader, offline) and sends only what
it read: per reading ("pass"), the text lines with their words' positions. The photo never
leaves the phone. Here the readings are lined up into receipt lines (sft.receipts), matched to
products, and the store is found by which nearby branch's shelf prices match the printed
amounts. The user checks the lines in the app and saves them.

Money is in agorot, as in the rest of the API.
"""

from __future__ import annotations

import datetime as dt
from datetime import date, timedelta
from typing import Annotated, Literal

from fastapi import HTTPException
from psycopg.types.json import Jsonb
from pydantic import BaseModel, Field, StringConstraints

from sft import receipts as rc
from sft.api import queries as q
from sft.geo import HOLON

Text = Annotated[str, StringConstraints(max_length=64)]
OcrWord = tuple[float, float, float, float, Text]  # x0, y0, x1, y1, text (photo pixels)
OcrLine = Annotated[list[OcrWord], Field(max_length=60)]
OcrPass = Annotated[list[OcrLine], Field(max_length=2000)]


Photo = Annotated[list[OcrPass], Field(min_length=1, max_length=4)]  # its readings


class ReceiptScan(BaseModel):
    # One photo's readings (older app versions), or several photos of one long receipt,
    # top to bottom, each with its readings.
    passes: list[OcrPass] | None = Field(default=None, min_length=1, max_length=4)
    photos: list[Photo] | None = Field(default=None, min_length=1, max_length=3)
    lat: float = Field(default=HOLON[0], ge=29.0, le=34.0)
    lon: float = Field(default=HOLON[1], ge=34.0, le=36.0)
    radius_km: float = Field(default=10.0, gt=0, le=q.MAX_RADIUS_KM)
    store_id: int | None = None  # the user picked the store; else it is found
    date: dt.date | None = None  # used when no date can be read on the receipt


class ReceiptLineIn(BaseModel):
    kind: Literal["item", "discount"]
    product_id: int | None = None
    code: Annotated[str, StringConstraints(max_length=14, pattern=r"^\d*$")] | None = None
    name: Annotated[str, StringConstraints(max_length=120)] | None = None
    qty: float | None = Field(default=None, gt=0, le=1000)
    weight_kg: float | None = Field(default=None, gt=0, le=1000)
    unit_price: int | None = Field(default=None, ge=0, le=10_000_000)
    amount: int = Field(ge=-10_000_000, le=10_000_000)


class ReceiptIn(BaseModel):
    store_id: int | None = None
    date: dt.date
    time: Annotated[str, StringConstraints(pattern=r"^\d{2}:\d{2}$")] | None = None
    total: int | None = Field(default=None, ge=0, le=100_000_000)
    lines: list[ReceiptLineIn] = Field(min_length=1, max_length=300)
    # what the phone read (ReceiptScan.photos), kept to re-read the receipt later
    reading: list[Photo] | None = Field(default=None, max_length=3)


def _agorot(shekels: float | None) -> int | None:
    return None if shekels is None else round(shekels * 100)


def _products(conn, codes: set[str], chains: set[str]) -> dict[str, list[dict]]:
    """Products each code could be: barcodes by GTIN, short codes as any of `chains`' own
    codes. Returns code -> [{product_id, name, chain}]."""
    gtins = {c.zfill(14): c for c in codes if len(c) >= 8}
    keys = {f"{ch}:{c}": c for c in codes if len(c) < 8 for ch in chains}
    if not gtins and not keys:
        return {}
    rows = conn.execute(
        "select product_id, gtin, item_key, chain_key, name_he from product"
        " where gtin = any(%s) or item_key = any(%s)",
        (list(gtins), list(keys)),
    ).fetchall()
    out: dict[str, list[dict]] = {}
    for pid, gtin, key, chain, name in rows:
        code = gtins.get(gtin) if gtin in gtins else keys.get(key)
        if code is not None:
            out.setdefault(code, []).append({"product_id": pid, "name": name, "chain": chain})
    return out


def _printed(line: rc.Line) -> float | None:
    return line.unit_price if line.weight is not None else line.amount


def _store_scores(
    lines: list[rc.Line], products: dict[str, list[dict]], prices: dict, stores: list[dict]
) -> dict[int, int]:
    """For each store: how many item lines have a candidate product whose shelf price there
    equals the printed price."""
    scores = {}
    for s in stores:
        sid, n = s["store_id"], 0
        for line in lines:
            printed = _agorot(_printed(line))
            if line.kind != "item" or printed is None:
                continue
            for code in line.candidates:
                hit = any(
                    prices.get((sid, p["product_id"])) == printed
                    for p in products.get(code, [])
                    if p["chain"] is None or p["chain"] == s["chain"]
                )
                if hit:
                    n += 1
                    break
        scores[sid] = n
    return scores


def _read_photos(photos: list[list]) -> tuple[list[rc.Line], float | None, list]:
    """Lines and printed total of a receipt from one or more photos, top to bottom; also
    every photo's rows, to look for the date."""
    all_rows, parts, total = [], [], None
    for photo in photos:
        passes = [rc.rows_from_lines(p) for p in photo]
        if not any(passes):
            continue
        all_rows += passes
        slots = rc.line_up(passes, rc.code_column(passes))
        lines = rc.build_lines(slots)
        parts.append(lines)
        total = rc.find_total(slots, lines) or total
    lines = rc.join_photos(parts)
    return lines, total, all_rows


def read(body: ReceiptScan, conn, now: date) -> dict:
    photos = body.photos or ([body.passes] if body.passes else [])
    lines, total, passes = _read_photos(photos)
    if not passes:
        raise HTTPException(422, "No text was read from the photo")
    printed_day, printed_time = rc.find_date(passes)
    day = body.date or now
    if printed_day and now - timedelta(days=120) <= date.fromisoformat(printed_day) <= now:
        day = date.fromisoformat(printed_day)

    stores = q.stores_near(conn, body.lat, body.lon, body.radius_km)
    if body.store_id is not None and all(s["store_id"] != body.store_id for s in stores):
        picked = q.store_rows(conn, [body.store_id]).get(body.store_id)
        if picked is None:
            raise HTTPException(404, "Unknown store")
        stores.append(picked)
    codes = {c for line in lines for c in line.candidates}
    products = _products(conn, codes, {s["chain"] for s in stores})
    pids = sorted({p["product_id"] for ps in products.values() for p in ps})
    sids = [s["store_id"] for s in stores]
    prices = q.prices_on(conn, sids, pids, day)
    if not prices and day != now:  # our price history may start after the purchase
        prices = q.prices_on(conn, sids, pids, now)

    scores = _store_scores(lines, products, prices, stores)
    if body.store_id is not None:
        store = next(s for s in stores if s["store_id"] == body.store_id)
    else:
        best = max(stores, key=lambda s: scores[s["store_id"]], default=None)  # nearest on ties
        store = best if best and scores[best["store_id"]] > 0 else None

    known = {}
    for code, ps in products.items():
        if store is not None:
            ps = [p for p in ps if p["chain"] in (None, store["chain"])]
        if not ps:
            continue
        p = ps[0]
        price = prices.get((store["store_id"], p["product_id"])) if store else None
        known[code] = {
            "product_id": p["product_id"],
            "name": p["name"],
            "price": None if price is None else price / 100,
        }
    out_lines = []
    for d in rc.resolve(lines, known):
        out_lines.append(
            {
                "kind": d["kind"],
                "code": d.get("code"),
                "product_id": d.get("product_id"),
                "name": d.get("product"),
                "amount": _agorot(d.get("amount")),
                # the amount was not read but filled in (a repeated item or the shelf price)
                "estimated": d.get("estimated", False),
                "weight_kg": d.get("weight"),
                "unit_price": _agorot(d.get("unit_price")),
                "shelf_price": _agorot(d.get("price")),
                "match": {"price agrees": "price", "product found": "product"}.get(
                    d.get("matched"), "none" if d["kind"] == "item" else None
                ),
                "options": [
                    {
                        "product_id": o["product_id"],
                        "code": o["code"],
                        "name": o["name"],
                        "shelf_price": _agorot(o.get("price")),
                    }
                    for o in d.get("options", [])
                ],
            }
        )
    ranked = sorted(stores, key=lambda s: -scores[s["store_id"]])[:5]
    return {
        "date": day.isoformat(),
        "date_printed": printed_day is not None and day.isoformat() == printed_day,
        "time": printed_time,
        "total": _agorot(total),
        "sum": sum(line["amount"] or 0 for line in out_lines),
        "store": _store_out(store) if store else None,
        "stores": [_store_out(s) | {"matches": scores[s["store_id"]]} for s in ranked],
        "lines": out_lines,
    }


def _store_out(s: dict) -> dict:
    keys = ("store_id", "chain", "chain_name_en", "chain_name_he", "name", "address", "city")
    return {k: s.get(k) for k in keys}


def save(body: ReceiptIn, user_id: str, conn) -> dict:
    chain = None
    if body.store_id is not None:
        store = q.store_rows(conn, [body.store_id]).get(body.store_id)
        if store is None:
            raise HTTPException(404, "Unknown store")
        chain = store["chain"]
    pids = {line.product_id for line in body.lines if line.product_id is not None}
    if pids and len(q.products_by_ids(conn, sorted(pids))) != len(pids):
        raise HTTPException(422, "Unknown product")
    rid = conn.execute(
        "insert into receipt (user_id, store_pk, chain_key, purchased_on, purchased_at,"
        " total_agorot, reading) values (%s, %s, %s, %s, %s, %s, %s) returning receipt_id",
        (
            user_id,
            body.store_id,
            chain,
            body.date,
            body.time,
            body.total,
            None if body.reading is None else Jsonb(body.reading),
        ),
    ).fetchone()[0]
    with conn.cursor() as cur:
        cur.executemany(
            "insert into receipt_line (receipt_id, line_no, kind, product_id, code, name, qty,"
            " weight_kg, unit_price_agorot, amount_agorot)"
            " values (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)",
            [
                (
                    rid,
                    n,
                    x.kind,
                    x.product_id,
                    x.code or None,
                    x.name,
                    x.qty,
                    x.weight_kg,
                    x.unit_price,
                    x.amount,
                )  # fmt: skip
                for n, x in enumerate(body.lines, 1)
            ],
        )
    conn.commit()
    return get_one(rid, user_id, conn)


def list_mine(user_id: str, conn, limit: int = 100, receipt_id: int | None = None) -> list[dict]:
    rows = conn.execute(
        """
        select r.receipt_id, r.purchased_on, r.purchased_at, r.total_agorot, r.store_pk,
               s.name, c.name_en, c.name_he, r.chain_key,
               count(l.*) filter (where l.kind = 'item'),
               coalesce(sum(l.amount_agorot), 0)
        from receipt r
        left join store s on s.store_pk = r.store_pk
        left join chain c on c.chain_key = r.chain_key
        left join receipt_line l on l.receipt_id = r.receipt_id
        where r.user_id = %s and (%s::bigint is null or r.receipt_id = %s)
        group by r.receipt_id, s.name, c.name_en, c.name_he
        order by r.purchased_on desc, r.receipt_id desc
        limit %s
        """,
        (user_id, receipt_id, receipt_id, limit),
    ).fetchall()
    return [
        {
            "receipt_id": r[0],
            "date": r[1].isoformat(),
            "time": r[2],
            "total": r[3],
            "store_id": r[4],
            "store_name": r[5],
            "chain_name_en": r[6],
            "chain_name_he": r[7],
            "chain": r[8],
            "items": r[9],
            "sum": int(r[10]),
        }  # fmt: skip
        for r in rows
    ]


def get_one(receipt_id: int, user_id: str, conn) -> dict:
    head = list_mine(user_id, conn, limit=1, receipt_id=receipt_id)
    if not head:
        raise HTTPException(404, "No such receipt")
    rows = conn.execute(
        """
        select l.line_no, l.kind, l.product_id, l.code, coalesce(p.name_he, l.name), l.qty,
               l.weight_kg, l.unit_price_agorot, l.amount_agorot
        from receipt_line l left join product p on p.product_id = l.product_id
        where l.receipt_id = %s order by l.line_no
        """,
        (receipt_id,),
    ).fetchall()
    return head[0] | {
        "lines": [
            {
                "line_no": r[0],
                "kind": r[1],
                "product_id": r[2],
                "code": r[3],
                "name": r[4],
                "qty": float(r[5]) if r[5] is not None else None,
                "weight_kg": float(r[6]) if r[6] is not None else None,
                "unit_price": r[7],
                "amount": r[8],
            }  # fmt: skip
            for r in rows
        ]
    }


def delete(receipt_id: int, user_id: str, conn) -> None:
    n = conn.execute(
        "delete from receipt where receipt_id = %s and user_id = %s", (receipt_id, user_id)
    ).rowcount
    conn.commit()
    if not n:
        raise HTTPException(404, "No such receipt")
