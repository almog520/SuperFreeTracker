"""SQL behind the API. Every function takes an open connection and returns plain data.

Money is in agorot (integers) everywhere; the app formats shekels.
"""

from __future__ import annotations

import math
from collections import defaultdict
from dataclasses import dataclass, field
from datetime import date, timedelta
from decimal import Decimal

from israeli_prices.gtin import to_gtin14

EARTH_KM = 6371.0
MAX_RADIUS_KM = 25.0

# Great-circle distance in km from (%(lat)s, %(lon)s) to the row's lat/lon.
DISTANCE_SQL = """
    2 * 6371.0 * asin(sqrt(
        power(sin(radians(s.lat - %(lat)s) / 2), 2)
        + cos(radians(%(lat)s)) * cos(radians(s.lat)) * power(sin(radians(s.lon - %(lon)s) / 2), 2)
    ))
"""


def item_key_for_barcode(code: str) -> str | None:
    return to_gtin14(code.strip())


# --- chains and clubs -----------------------------------------------------------------------


def chains(conn) -> list[dict]:
    clubs = defaultdict(list)
    for r in conn.execute(
        "select club_id, chain_key, club_type, label, name_he, name_en, is_public,"
        " join_info_he, join_info_en from club order by chain_key, club_type, club_id"
    ).fetchall():
        clubs[r[1]].append(
            {
                "club_id": r[0],
                "kind": "club" if r[2] == 1 else "credit_card",
                "label": r[3],
                "name_he": r[4],
                "name_en": r[5],
                "is_public": r[6],
                "join_info_he": r[7],
                "join_info_en": r[8],
            }  # fmt: skip
        )
    return [
        {
            "chain": k,
            "name_en": en,
            "name_he": he,
            "source": src,
            "sector": sector,
            "clubs": clubs.get(k, []),
        }
        for k, en, he, src, sector in conn.execute(
            "select chain_key, name_en, name_he, source, sector from chain order by name_en"
        ).fetchall()
    ]


# --- stores ---------------------------------------------------------------------------------


def stores_near(
    conn, lat: float, lon: float, radius_km: float, sectors: list[str] | None = None
) -> list[dict]:
    """Active, physical branches with prices within radius_km of the point, nearest first.
    Branches that stopped selling (``no_sales_since``) are left out. That column is read through
    to_jsonb so the API keeps working if it is deployed before the migration that adds it.
    ``sectors`` (e.g. ["supermarket"]) keeps only those kinds of chain; empty or None keeps all."""
    rows = conn.execute(
        f"""
        select * from (
            select s.store_pk, s.chain_key, c.name_en, c.name_he, s.branch_code,
                   s.sub_chain_name, s.name, s.address, s.city_name, s.lat, s.lon,
                   s.geo_precision, {DISTANCE_SQL} as km, c.sector,
                   (select max(price_date) from price_load l where l.store_pk = s.store_pk)
                       as prices_date
            from store s join chain c using (chain_key)
            where s.is_active and not coalesce(s.is_online, false) and s.lat is not null
              and to_jsonb(s) ->> 'no_sales_since' is null
              and (cardinality(%(sectors)s::text[]) = 0 or c.sector = any(%(sectors)s::text[]))
        ) t
        where km <= %(r)s and prices_date is not null
        order by km
        """,
        {"lat": lat, "lon": lon, "r": radius_km, "sectors": list(sectors or [])},
    ).fetchall()
    return [
        {
            "store_id": r[0],
            "chain": r[1],
            "chain_name_en": r[2],
            "chain_name_he": r[3],
            "branch_code": r[4],
            "brand": r[5],
            "name": r[6],
            "address": r[7],
            "city": r[8],
            "lat": r[9],
            "lon": r[10],
            "location_precision": r[11],
            "distance_km": round(r[12], 2),
            "sector": r[13],
            "prices_date": r[14],
        }  # fmt: skip
        for r in rows
    ]


# --- products -------------------------------------------------------------------------------

PRODUCT_COLUMNS = (
    "p.product_id, p.gtin, p.item_key, p.chain_key, p.name_he, p.name_en, p.manufacturer,"
    " p.quantity, p.unit_of_measure, p.is_weighted"
)


def _product(r) -> dict:
    return {
        "product_id": r[0], "barcode": r[1].lstrip("0") if r[1] else None, "item_key": r[2],
        "chain": r[3], "name_he": r[4], "name_en": r[5], "manufacturer": r[6],
        "quantity": float(r[7]) if r[7] is not None else None, "unit": r[8],
        "is_weighted": bool(r[9]),
    }  # fmt: skip


def product_by_id(conn, product_id: int) -> dict | None:
    r = conn.execute(
        f"select {PRODUCT_COLUMNS} from product p where p.product_id = %s", (product_id,)
    ).fetchone()
    return _product(r) if r else None


def product_by_barcode(conn, code: str) -> dict | None:
    key = item_key_for_barcode(code)
    if not key:
        return None
    r = conn.execute(
        f"select {PRODUCT_COLUMNS} from product p where p.item_key = %s", (key,)
    ).fetchone()
    return _product(r) if r else None


def search_products(conn, q: str, limit: int) -> list[dict]:
    """By barcode when q is all digits, else every word of q in the Hebrew or English name.
    Products sold at more branches come first."""
    q = q.strip()
    if q.isdigit():
        p = product_by_barcode(conn, q)
        return [p] if p else []
    words = [w for w in q.split() if w][:6]
    if not words:
        return []
    where = " and ".join("(p.name_he ilike %s or coalesce(p.name_en, '') ilike %s)" for _ in words)
    args = [x for w in words for x in (f"%{w}%", f"%{w}%")]
    rows = conn.execute(
        f"""
        with hit as (
            select p.product_id from product p where {where}
            order by length(p.name_he), p.product_id limit 300
        ),
        n as (
            select h.product_id, count(*) as stores from price_history h
            where h.valid_to is null and h.product_id in (select product_id from hit)
            group by 1
        )
        select {PRODUCT_COLUMNS}, coalesce(n.stores, 0)
        from hit join product p using (product_id) left join n using (product_id)
        order by coalesce(n.stores, 0) desc, length(p.name_he), p.product_id
        limit %s
        """,
        [*args, limit],
    ).fetchall()
    return [_product(r) | {"store_count": r[10]} for r in rows]


# --- price history --------------------------------------------------------------------------


def price_history(conn, product_id: int, store_id: int, days: int, today: date) -> dict:
    """Price periods of a product at a branch over the last ``days`` days, oldest first, and
    the regular-price statistics of the last 30 days."""
    since = today - timedelta(days=days)
    periods = conn.execute(
        """
        select price_agorot, unit_price_agorot, valid_from, valid_to from price_history
        where store_pk = %s and product_id = %s and (valid_to is null or valid_to > %s)
        order by valid_from
        """,
        (store_id, product_id, since),
    ).fetchall()
    out = [
        {"price": p, "unit_price": u, "valid_from": max(f, since), "valid_to": t}
        for p, u, f, t in periods
    ]
    return {"periods": out, "last_30_days": window_stats(out, today, 30)}


def window_stats(periods: list[dict], today: date, days: int) -> dict | None:
    """Min, max and day-weighted median of the regular price over the last ``days`` days."""
    start = today - timedelta(days=days - 1)
    daily: list[int] = []
    for p in periods:
        lo = max(p["valid_from"], start)
        hi = min(p["valid_to"] or today + timedelta(days=1), today + timedelta(days=1))
        daily += [p["price"]] * max(0, (hi - lo).days)
    if not daily:
        return None
    daily.sort()
    n = len(daily)
    median = daily[n // 2] if n % 2 else (daily[n // 2 - 1] + daily[n // 2]) // 2
    return {"min": daily[0], "max": daily[-1], "median": median, "days_known": n}


# --- current prices and the shopping list ---------------------------------------------------


@dataclass
class Line:
    product_id: int
    qty: Decimal
    regular: int  # per unit
    deal: int | None = None  # per unit, when a deal applies
    promo_id: int | None = None
    promo_text: str | None = None
    min_qty: Decimal = Decimal(1)
    max_qty: Decimal | None = None

    @property
    def deal_units(self) -> Decimal:
        """Units the deal covers: whole multiples of its minimum, capped by its limit."""
        if self.deal is None:
            return Decimal(0)
        units = self.qty
        if self.min_qty > 1:
            units = Decimal(math.floor(self.qty / self.min_qty)) * self.min_qty
        if self.max_qty:
            units = min(units, self.max_qty)
        return units

    @property
    def total(self) -> int:
        units = self.deal_units
        cost = (self.deal or 0) * units + self.regular * (self.qty - units)
        return int(cost.quantize(Decimal(1)))

    @property
    def regular_total(self) -> int:
        return int((self.regular * self.qty).quantize(Decimal(1)))


@dataclass
class StoreBasket:
    store_id: int
    lines: dict[int, Line] = field(default_factory=dict)

    @property
    def total(self) -> int:
        return sum(line.total for line in self.lines.values())

    @property
    def regular_total(self) -> int:
        return sum(line.regular_total for line in self.lines.values())


def baskets(
    conn, store_ids: list[int], items: dict[int, Decimal], clubs: list[int]
) -> dict[int, StoreBasket]:
    """Each branch's price for each list item, with the best deal open to a shopper in
    ``clubs``. A deal needs: no other condition, the shopper's club (or none), the quantity,
    and a basket at least its minimum (the branch's regular total for the list)."""
    if not store_ids or not items:
        return {}
    pids = list(items)
    out = {s: StoreBasket(s) for s in store_ids}
    for store, pid, price in conn.execute(
        """
        select store_pk, product_id, price_agorot from price_history
        where store_pk = any(%s) and product_id = any(%s) and valid_to is null
        """,
        (store_ids, pids),
    ).fetchall():
        out[store].lines[pid] = Line(pid, items[pid], price)
    offers = conn.execute(
        """
        select o.store_pk, o.product_id, o.deal_agorot, o.promo_pk, o.min_qty,
               o.min_basket_agorot, p.max_qty, p.description
        from promo_offer o join promotion p using (promo_pk)
        where o.store_pk = any(%s) and o.product_id = any(%s) and not o.other_condition
          and (cardinality(o.club_any) = 0 or o.club_any && %s::integer[])
          and o.deal_agorot < o.regular_agorot
        order by o.deal_agorot, o.promo_pk
        """,
        (store_ids, pids, clubs),
    ).fetchall()
    for store, pid, deal, promo, min_qty, min_basket, max_qty, text in offers:
        basket = out[store]
        line = basket.lines.get(pid)
        if line is None or line.deal is not None:  # cheapest first: keep the first that fits
            continue
        if min_qty > line.qty or (min_basket or 0) > basket.regular_total:
            continue
        line.deal, line.promo_id, line.promo_text = deal, promo, text
        line.min_qty, line.max_qty = Decimal(min_qty), max_qty
    return out


def store_rows(conn, store_ids: list[int]) -> dict[int, dict]:
    rows = conn.execute(
        "select s.store_pk, s.chain_key, c.name_en, c.name_he, s.name, s.address, s.city_name"
        " from store s join chain c using (chain_key) where s.store_pk = any(%s)",
        (store_ids,),
    ).fetchall()
    return {
        r[0]: {
            "store_id": r[0],
            "chain": r[1],
            "chain_name_en": r[2],
            "chain_name_he": r[3],
            "name": r[4],
            "address": r[5],
            "city": r[6],
        }  # fmt: skip
        for r in rows
    }


def products_by_ids(conn, pids: list[int]) -> dict[int, dict]:
    rows = conn.execute(
        f"select {PRODUCT_COLUMNS} from product p where p.product_id = any(%s)", (pids,)
    ).fetchall()
    return {r[0]: _product(r) for r in rows}


# --- deals of the day -----------------------------------------------------------------------


def deals(conn, store_ids: list[int], clubs: list[int], today: date, limit: int) -> list[dict]:
    """The biggest savings at the given branches today, one per product (its best branch):
    promotions open to the shopper, and regular prices that dropped in the last two days."""
    if not store_ids:
        return []
    rows = conn.execute(
        """
        with promo as (
            select o.store_pk, o.product_id, o.regular_agorot as was, o.deal_agorot as now,
                   o.min_qty, o.promo_pk, 'promotion' as kind
            from promo_offer o
            where o.store_pk = any(%(s)s) and not o.other_condition
              and o.min_basket_agorot is null and o.deal_agorot < o.regular_agorot
              and (cardinality(o.club_any) = 0 or o.club_any && %(c)s::integer[])
        ),
        drop as (
            select h.store_pk, h.product_id, prev.price_agorot as was, h.price_agorot as now,
                   1::numeric as min_qty, null::bigint as promo_pk, 'price_drop' as kind
            from price_history h
            join price_history prev on prev.store_pk = h.store_pk
                 and prev.product_id = h.product_id and prev.valid_to = h.valid_from
            where h.store_pk = any(%(s)s) and h.valid_to is null
              and h.valid_from >= %(d)s::date - 1 and prev.price_agorot > h.price_agorot
        ),
        best as (
            select distinct on (product_id) *, 1 - now::numeric / was as saving
            from (select * from promo union all select * from drop) x
            where was > 0
            order by product_id, now::numeric / was, now
        )
        select b.product_id, b.store_pk, b.was, b.now, b.min_qty, b.kind, p.description,
               b.saving
        from best b left join promotion p using (promo_pk)
        where b.saving >= 0.05
        order by b.saving desc, b.product_id
        limit %(n)s
        """,
        {"s": store_ids, "c": clubs, "d": today, "n": limit},
    ).fetchall()
    return [
        {
            "product_id": r[0],
            "store_id": r[1],
            "regular_price": r[2],
            "deal_price": r[3],
            "min_qty": float(r[4]),
            "kind": r[5],
            "promotion_text": r[6],
            "saving_pct": round(float(r[7]) * 100, 1),
        }  # fmt: skip
        for r in rows
    ]


def stats_for(conn, pairs: list[tuple[int, int]], today: date) -> dict[tuple[int, int], dict]:
    """Last-30-day regular price stats for many (store_id, product_id) pairs in one query."""
    if not pairs:
        return {}
    since = today - timedelta(days=30)
    stores = [s for s, _ in pairs]
    products = [p for _, p in pairs]
    rows = conn.execute(
        """
        select h.store_pk, h.product_id, h.price_agorot, h.valid_from, h.valid_to
        from price_history h
        join unnest(%s::bigint[], %s::integer[]) as want(store_pk, product_id)
          on want.store_pk = h.store_pk and want.product_id = h.product_id
        where h.valid_to is null or h.valid_to > %s
        """,
        (stores, products, since),
    ).fetchall()
    periods: dict[tuple[int, int], list[dict]] = defaultdict(list)
    for s, p, price, f, t in rows:
        periods[(s, p)].append({"price": price, "valid_from": f, "valid_to": t})
    return {k: window_stats(v, today, 30) for k, v in periods.items()}


# --- price-drop alerts ----------------------------------------------------------------------


def prices_on(
    conn, store_ids: list[int], product_ids: list[int], day: date
) -> dict[tuple[int, int], int]:
    """Regular price of each (store, product) on ``day``, where it was sold then."""
    if not store_ids or not product_ids:
        return {}
    rows = conn.execute(
        """
        select store_pk, product_id, price_agorot from price_history
        where store_pk = any(%s) and product_id = any(%s)
          and valid_from <= %s and (valid_to is null or valid_to > %s)
        """,
        (store_ids, product_ids, day, day),
    ).fetchall()
    return {(s, p): price for s, p, price in rows}


def promo_starts(conn, promo_ids: list[int]) -> dict[int, date | None]:
    """When each promotion started (None when the chain did not say)."""
    if not promo_ids:
        return {}
    rows = conn.execute(
        "select promo_pk, starts_at from promotion where promo_pk = any(%s)", (promo_ids,)
    ).fetchall()
    return {pk: (start.date() if start else None) for pk, start in rows}
