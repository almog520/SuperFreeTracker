"""SuperFreeTracker API (milestone 9). Read-only price data for the app.

Run locally: ``uvicorn sft.api.app:app --reload`` with DATABASE_URL set.
Money is in agorot (integers): 790 means ₪7.90.
"""

from __future__ import annotations

import threading
from contextlib import asynccontextmanager
from datetime import date, datetime, timedelta
from decimal import Decimal
from typing import Annotated, Literal
from zoneinfo import ZoneInfo

from fastapi import Depends, FastAPI, HTTPException, Query, Request
from pydantic import BaseModel, Field

from sft import alerts as al
from sft.api import queries as q
from sft.api import receipts as rx
from sft.api.auth import CurrentUser, SavedSettings
from sft.api.auth import router as auth_router
from sft.db import database_url
from sft.geo import HOLON
from sft.verdict import verdict

ISRAEL = ZoneInfo("Asia/Jerusalem")


def today() -> date:
    return datetime.now(ISRAEL).date()


@asynccontextmanager
async def lifespan(app: FastAPI):
    from psycopg_pool import ConnectionPool

    pool = ConnectionPool(
        database_url(), min_size=1, max_size=5, open=True, check=ConnectionPool.check_connection
    )  # noqa: E501
    app.state.pool = pool
    # In the background: start-up must not wait on the database (Render's cold start, and the
    # CI smoke test that runs the image with no database).
    threading.Thread(target=_migrate, args=(pool,), daemon=True).start()
    try:
        yield
    finally:
        pool.close()


def _migrate(pool) -> None:
    """Apply new SQL migrations on start, so a deploy does not keep querying a column a data job
    has not added yet. Best effort: the API runs even if this fails."""
    import logging

    from sft.migrate import migrate

    try:
        with pool.connection(timeout=60) as conn:
            applied = migrate(conn)
        if applied:
            logging.getLogger(__name__).warning("applied migrations: %s", applied)
    except Exception:  # noqa: BLE001
        logging.getLogger(__name__).exception("migrations failed on start")


app = FastAPI(
    title="SuperFreeTracker API",
    version="0.1.0",
    description="Supermarket prices near you, from the chains' price transparency files.",
    lifespan=lifespan,
)
app.include_router(auth_router)


def get_conn(request: Request):
    """A read-only connection. The flag stays on the pooled connection, so the write
    dependency below turns it off again."""
    with request.app.state.pool.connection() as conn:
        conn.read_only = True
        yield conn


def get_write_conn(request: Request):
    with request.app.state.pool.connection() as conn:
        conn.read_only = False
        yield conn


def get_today() -> date:
    return today()


Conn = Annotated[object, Depends(get_conn)]
WriteConn = Annotated[object, Depends(get_write_conn)]
Today = Annotated[date, Depends(get_today)]
Lat = Annotated[float, Query(ge=29.0, le=34.0, description="Latitude (Israel)")]
Lon = Annotated[float, Query(ge=34.0, le=36.0, description="Longitude (Israel)")]
Radius = Annotated[float, Query(gt=0, le=q.MAX_RADIUS_KM, description="Radius in km")]
Clubs = Annotated[list[int], Query(description="Club ids the shopper has")]
Sectors = Annotated[
    list[Literal["supermarket", "pharmacy"]],
    Query(alias="sector", description="Kinds of chain to include (repeat it); none means all"),
]


# --- request bodies -------------------------------------------------------------------------


class ListItem(BaseModel):
    product_id: int
    qty: Decimal = Field(default=Decimal(1), gt=0, le=1000)


class Basket(BaseModel):
    items: list[ListItem] = Field(min_length=1, max_length=200)
    lat: float = Field(default=HOLON[0], ge=29.0, le=34.0)
    lon: float = Field(default=HOLON[1], ge=34.0, le=36.0)
    radius_km: float = Field(default=5.0, gt=0, le=q.MAX_RADIUS_KM)
    clubs: list[int] = Field(default_factory=list)
    # Kinds of chain to include, e.g. ["supermarket"] to leave out drugstores. Empty: all.
    sectors: list[Literal["supermarket", "pharmacy"]] = Field(default_factory=list)


# --- endpoints ------------------------------------------------------------------------------


@app.get("/health")
def health(conn: Conn):
    conn.execute("select 1")
    return {"status": "ok"}


@app.get("/chains")
def chains(conn: Conn):
    """Chains and every club or credit card found in their promotions."""
    return q.chains(conn)


@app.get("/stores/near")
def stores_near(
    conn: Conn,
    lat: Lat,
    lon: Lon,
    radius_km: Radius = 5.0,
    sectors: Sectors = [],  # noqa: B006
):
    """Branches with prices within radius_km of the point, nearest first."""
    return q.stores_near(conn, lat, lon, radius_km, sectors)


@app.get("/products/search")
def search(conn: Conn, q_: Annotated[str, Query(alias="q", min_length=2, max_length=80)],
           limit: Annotated[int, Query(ge=1, le=50)] = 20):  # fmt: skip
    """By barcode (digits) or by words in the name."""
    return q.search_products(conn, q_, limit)


@app.get("/products/barcode/{code}")
def product_by_barcode(code: str, conn: Conn, now: Today, lat: Lat = HOLON[0], lon: Lon = HOLON[1],
                       radius_km: Radius = 5.0, clubs: Clubs = []):  # noqa: B006  # fmt: skip
    """A scanned product and its price at each nearby branch, cheapest first."""
    if not code.isdigit() or not 7 <= len(code) <= 14:
        raise HTTPException(422, "A barcode is 7 to 14 digits")
    product = q.product_by_barcode(conn, code)
    if not product:
        raise HTTPException(404, "Unknown barcode")
    return product | {"prices": _prices_near(conn, product["product_id"], lat, lon, radius_km,
                                             clubs, now)}  # fmt: skip


@app.get("/products/{product_id}")
def product(product_id: int, conn: Conn, now: Today, lat: Lat = HOLON[0], lon: Lon = HOLON[1],
            radius_km: Radius = 5.0, clubs: Clubs = []):  # noqa: B006  # fmt: skip
    """A product and its price at each nearby branch, cheapest first."""
    p = q.product_by_id(conn, product_id)
    if not p:
        raise HTTPException(404, "Unknown product")
    return p | {"prices": _prices_near(conn, product_id, lat, lon, radius_km, clubs, now)}


def _prices_near(conn, product_id, lat, lon, radius_km, clubs, now) -> list[dict]:
    near = {s["store_id"]: s for s in q.stores_near(conn, lat, lon, radius_km)}
    baskets = q.baskets(conn, list(near), {product_id: Decimal(1)}, clubs)
    stats = q.stats_for(conn, [(sid, product_id) for sid in baskets], now)
    out = []
    for sid, b in baskets.items():
        line = b.lines.get(product_id)
        if line:
            row = near[sid] | _line(line)
            st = stats.get((sid, product_id))
            row["last_30_days"] = st
            row["verdict"] = verdict(row["price"], row["price"] < line.regular, st)
            out.append(row)
    return sorted(out, key=lambda r: (r["price"], r["distance_km"]))


def _line(line: q.Line) -> dict:
    return {
        "regular_price": line.regular,
        "price": line.deal if line.deal is not None and line.min_qty <= 1 else line.regular,
        "deal_price": line.deal,
        "deal_min_qty": float(line.min_qty) if line.deal is not None else None,
        "deal_text": line.promo_text,
    }


@app.get("/products/{product_id}/history")
def history(product_id: int, conn: Conn, now: Today,
            store_id: Annotated[int, Query(description="Branch (store_id from /stores/near)")],
            days: Annotated[int, Query(ge=7, le=730)] = 90,
            clubs: Clubs = []):  # noqa: B006  # fmt: skip
    """Price periods of the product at the branch (a step chart), the last 30 days' stats, and
    today's price there with its verdict (great, real, normal, fake or unknown)."""
    if not q.product_by_id(conn, product_id):
        raise HTTPException(404, "Unknown product")
    out = q.price_history(conn, product_id, store_id, days, now)
    line = q.baskets(conn, [store_id], {product_id: Decimal(1)}, clubs)[store_id].lines.get(
        product_id
    )
    if line is None:
        return out | {"current": None, "verdict": "unknown"}
    current = _line(line)
    return out | {
        "current": current,
        "verdict": verdict(
            current["price"], current["price"] < line.regular, out["last_30_days"]
        ),  # fmt: skip
    }


@app.post("/compare")
def compare(basket: Basket, conn: Conn):
    """The list's total at each nearby branch: complete baskets first, then cheapest."""
    items = _items(basket)
    near = {
        s["store_id"]: s
        for s in q.stores_near(conn, basket.lat, basket.lon, basket.radius_km, basket.sectors)
    }
    found = q.baskets(conn, list(near), items, basket.clubs)
    names = q.products_by_ids(conn, list(items))
    rows = []
    for sid, b in found.items():
        if not b.lines:
            continue
        rows.append(
            near[sid]
            | {
                "total": b.total,
                "regular_total": b.regular_total,
                "saving": b.regular_total - b.total,
                "items_found": len(b.lines),
                "items_missing": [pid for pid in items if pid not in b.lines],
                "lines": [
                    {
                        "product_id": pid,
                        "name_he": names.get(pid, {}).get("name_he"),
                        "qty": float(line.qty),
                        "total": line.total,
                        **_line(line),
                    }  # fmt: skip
                    for pid, line in b.lines.items()
                ],
            }
        )
    rows.sort(key=lambda r: (len(r["items_missing"]), r["total"], r["distance_km"]))
    return {"items": len(items), "stores": rows}


@app.post("/clubs/savings")
def club_savings(basket: Basket, conn: Conn):
    """For each public club the shopper does not have: how much cheaper the list gets at that
    chain's best nearby branch by joining. Only branches with every item count."""
    items = _items(basket)
    near = q.stores_near(conn, basket.lat, basket.lon, basket.radius_km, basket.sectors)
    by_chain: dict[str, list[int]] = {}
    for s in near:
        by_chain.setdefault(s["chain"], []).append(s["store_id"])
    out = []
    for chain in q.chains(conn):
        stores = by_chain.get(chain["chain"])
        if not stores:
            continue
        without = _best_complete(q.baskets(conn, stores, items, basket.clubs), len(items))
        if without is None:
            continue
        for club in chain["clubs"]:
            if not club["is_public"] or club["club_id"] in basket.clubs:
                continue
            with_club = _best_complete(
                q.baskets(conn, stores, items, [*basket.clubs, club["club_id"]]), len(items)
            )
            out.append(
                {
                    "club_id": club["club_id"],
                    "chain": chain["chain"],
                    "name_he": club["name_he"],
                    "name_en": club["name_en"],
                    "kind": club["kind"],
                    "join_info_he": club["join_info_he"],
                    "join_info_en": club["join_info_en"],
                    "total_without": without,
                    "total_with": with_club,
                    "saving": without - with_club,
                }  # fmt: skip
            )
    out.sort(key=lambda r: (-r["saving"], r["club_id"]))
    return out


def _best_complete(baskets: dict, n_items: int) -> int | None:
    totals = [b.total for b in baskets.values() if len(b.lines) == n_items]
    return min(totals) if totals else None


def _items(basket: Basket) -> dict[int, Decimal]:
    items: dict[int, Decimal] = {}
    for it in basket.items:
        items[it.product_id] = items.get(it.product_id, Decimal(0)) + it.qty
    return items


@app.get("/deals")
def deals(conn: Conn, now: Today, lat: Lat = HOLON[0], lon: Lon = HOLON[1],
          radius_km: Radius = 5.0, clubs: Clubs = [],  # noqa: B006
          limit: Annotated[int, Query(ge=1, le=100)] = 30,
          sectors: Sectors = []):  # noqa: B006  # fmt: skip
    """Deals of the day: the biggest savings near you, one per product, at its best branch.
    Fake deals (not below the last 30 days' usual price) are left out."""
    near = {s["store_id"]: s for s in q.stores_near(conn, lat, lon, radius_km, sectors)}
    # Ask for more than needed: fake deals are dropped below.
    found = q.deals(conn, list(near), clubs, now, limit * 3)
    stats = q.stats_for(conn, [(d["store_id"], d["product_id"]) for d in found], now)
    kept = []
    for d in found:
        v = verdict(d["deal_price"], True, stats.get((d["store_id"], d["product_id"])))
        if v != "fake":
            kept.append(d | {"verdict": v})
    kept = kept[:limit]
    names = q.products_by_ids(conn, [d["product_id"] for d in kept])
    return [d | {"product": names.get(d["product_id"]), "store": near[d["store_id"]]} for d in kept]


class AlertsRequest(Basket):
    since: date | None = Field(
        default=None,
        description="The day to compare with (the app's last check). Default: a week ago.",
    )
    min_drop_pct: float = Field(default=5, ge=0, le=90)


@app.post("/alerts")
def alerts(body: AlertsRequest, conn: Conn, now: Today):
    """Price drops on the list's items near the shopper: for each item, today's best price
    nearby (with deals open to their clubs) against the best regular price nearby on `since`.
    One alert per item at most, biggest drop first. See sft/alerts.py for the rules."""
    since = body.since or now - timedelta(days=7)
    since = min(max(since, now - timedelta(days=60)), now - timedelta(days=1))
    items = _items(body)
    near = {
        s["store_id"]: s
        for s in q.stores_near(conn, body.lat, body.lon, body.radius_km, body.sectors)
    }
    found = q.baskets(conn, list(near), items, body.clubs)
    before = q.prices_on(conn, list(near), list(items), since)
    stats = q.stats_for(
        conn, [(sid, pid) for sid, b in found.items() for pid in b.lines], now
    )  # fmt: skip
    starts = q.promo_starts(
        conn, [ln.promo_id for b in found.values() for ln in b.lines.values() if ln.promo_id]
    )
    offers: dict[int, list[al.Offer]] = {}
    for sid, b in found.items():
        for pid, line in b.lines.items():
            unit = round(line.total / line.qty)
            is_deal = unit < line.regular
            offers.setdefault(pid, []).append(
                al.Offer(
                    store_id=sid,
                    unit_price=unit,
                    regular_price=line.regular,
                    is_deal=is_deal,
                    deal_text=line.promo_text if is_deal else None,
                    deal_start=starts.get(line.promo_id) if is_deal else None,
                    verdict=verdict(unit, is_deal, stats.get((sid, pid))),
                )
            )
    out = []
    for pid in items:
        was = {sid: price for (sid, p), price in before.items() if p == pid}
        a = al.find_drop(pid, offers.get(pid, []), was, since, body.min_drop_pct)
        if a:
            out.append(a)
    out.sort(key=lambda a: (-a.drop_pct, a.product_id))
    names = q.products_by_ids(conn, [a.product_id for a in out])
    return {
        "since": since,
        "alerts": [
            {
                "product": names.get(a.product_id),
                "store": near[a.offer.store_id],
                "kind": a.kind,
                "price": a.offer.unit_price,
                "regular_price": a.offer.regular_price,
                "deal_text": a.offer.deal_text,
                "verdict": a.offer.verdict,
                "was_price": a.was_price,
                "was_store_id": a.was_store_id,
                "saving": a.saving,
                "drop_pct": a.drop_pct,
            }  # fmt: skip
            for a in out
        ],
    }


# --- signed-in user (milestone 10) ----------------------------------------------------------


@app.get("/me")
def me(user: CurrentUser, conn: Conn):
    """Who is signed in. Name and email come from Neon Auth's user table when readable."""
    name, email, image = user.name, user.email, None
    try:
        row = conn.execute(
            'select name, email, image from neon_auth."user" where id::text = %s', (user.id,)
        ).fetchone()
        if row:
            name, email, image = row
    except Exception:  # noqa: BLE001 - neon_auth may be absent (tests) or not readable
        conn.rollback()
    return {"user_id": user.id, "name": name, "email": email, "image": image}


@app.get("/me/settings")
def get_settings(user: CurrentUser, conn: Conn):
    row = conn.execute(
        "select settings, updated_at from user_settings where user_id = %s", (user.id,)
    ).fetchone()
    if not row:
        return {"settings": None, "updated_at": None}
    return {"settings": row[0], "updated_at": row[1]}


@app.put("/me/settings")
def put_settings(body: SavedSettings, user: CurrentUser, conn: WriteConn):
    from psycopg.types.json import Jsonb

    row = conn.execute(
        "insert into user_settings (user_id, settings) values (%s, %s)"
        " on conflict (user_id) do update set settings = excluded.settings, updated_at = now()"
        " returning updated_at",
        (user.id, Jsonb(body.model_dump())),
    ).fetchone()
    conn.commit()
    return {"settings": body.model_dump(), "updated_at": row[0]}


# --- scanned receipts (receipts phase 1) ----------------------------------------------------


@app.post("/me/receipts/read")
def read_receipt(body: rx.ReceiptScan, user: CurrentUser, conn: Conn, now: Today):
    """What the phone read on a receipt photo -> receipt lines matched to products, and the
    store (found by its shelf prices, or the one given). Saves nothing."""
    return rx.read(body, conn, now)


@app.post("/me/receipts")
def save_receipt(body: rx.ReceiptIn, user: CurrentUser, conn: WriteConn):
    """Save a receipt the user checked."""
    return rx.save(body, user.id, conn)


@app.get("/me/receipts")
def my_receipts(user: CurrentUser, conn: Conn):
    """My receipts, newest first."""
    return rx.list_mine(user.id, conn)


@app.get("/me/receipts/{receipt_id}")
def my_receipt(receipt_id: int, user: CurrentUser, conn: Conn):
    return rx.get_one(receipt_id, user.id, conn)


@app.delete("/me/receipts/{receipt_id}", status_code=204)
def delete_receipt(receipt_id: int, user: CurrentUser, conn: WriteConn):
    rx.delete(receipt_id, user.id, conn)
