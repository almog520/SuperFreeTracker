"""Write a day's prices into price_history as a type 2 slowly changing dimension.

For one store and one price date D, given that store's full price list (its PriceFull file):

- price unchanged        -> nothing written
- price changed          -> close the current row (valid_to = D), insert a new row from D
- new product            -> insert a row from D
- product no longer sold -> close its current row (valid_to = D)
- D already loaded       -> a correction: rows that started on D are updated in place
- D older than the store's latest loaded date -> refused (StaleSnapshot), nothing written

valid_to is exclusive: a row with valid_from = 2026-12-01 and valid_to = 2026-12-05 was the price
on Dec 1 to Dec 4.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from decimal import ROUND_HALF_UP, Decimal

import psycopg


class StaleSnapshot(Exception):
    """The store already has prices for a later date."""


@dataclass
class ProductRow:
    item_key: str
    gtin: str | None
    chain_key: str | None
    name_he: str
    manufacturer: str | None = None
    quantity: Decimal | None = None
    unit_qty: str | None = None
    unit_of_measure: str | None = None
    is_weighted: bool = False


@dataclass
class MergeResult:
    inserted: int = 0  # new products at this store plus changed prices
    changed: int = 0  # current rows closed because the price changed
    removed: int = 0  # current rows closed because the product disappeared
    corrected: int = 0  # same-day rows updated in place
    unchanged: int = 0
    held: bool = False  # list much shorter than the last one: previous prices kept


def to_agorot(value) -> int | None:
    if value is None or value == "":
        return None
    try:
        return int((Decimal(str(value)) * 100).quantize(Decimal(1), rounding=ROUND_HALF_UP))
    except ArithmeticError:
        return None


def upsert_products(conn: psycopg.Connection, products: list[ProductRow]) -> dict[str, int]:
    """Insert unknown products, fill blank details of known ones; return item_key -> id."""
    if not products:
        return {}
    unique = {p.item_key: p for p in products}
    with conn.cursor() as cur:
        cur.execute(
            "create temp table stg_product (item_key text primary key, gtin text,"
            " chain_key text, name_he text, manufacturer text, quantity numeric(12,3),"
            " unit_qty text, unit_of_measure text, is_weighted boolean) on commit drop"
        )
        with cur.copy(
            "copy stg_product (item_key, gtin, chain_key, name_he, manufacturer, quantity,"
            " unit_qty, unit_of_measure, is_weighted) from stdin"
        ) as copy:
            for p in unique.values():
                copy.write_row(
                    (
                        p.item_key, p.gtin, p.chain_key, p.name_he, p.manufacturer,
                        p.quantity, p.unit_qty, p.unit_of_measure, p.is_weighted,
                    )
                )  # fmt: skip
        cur.execute(
            """
            insert into product (item_key, gtin, chain_key, name_he, manufacturer, quantity,
                                 unit_qty, unit_of_measure, is_weighted)
            select item_key, gtin, chain_key, name_he, manufacturer, quantity, unit_qty,
                   unit_of_measure, coalesce(is_weighted, false)
            from stg_product
            order by item_key  -- one lock order for all writers, so parallel loads can't deadlock
            on conflict (item_key) do update set
                manufacturer = coalesce(product.manufacturer, excluded.manufacturer),
                quantity = coalesce(product.quantity, excluded.quantity),
                unit_qty = coalesce(product.unit_qty, excluded.unit_qty),
                unit_of_measure = coalesce(product.unit_of_measure, excluded.unit_of_measure)
            -- Only when the new row fills a blank. Without this, a product whose source never
            -- has (say) a manufacturer was rewritten on every load: 1.9M updates of 78k rows
            -- bloated the table from 12 MB to 120 MB in a day.
            where (product.manufacturer is null and excluded.manufacturer is not null)
               or (product.quantity is null and excluded.quantity is not null)
               or (product.unit_qty is null and excluded.unit_qty is not null)
               or (product.unit_of_measure is null and excluded.unit_of_measure is not null)
            """
        )
        rows = cur.execute(
            "select p.item_key, p.product_id from product p join stg_product s using (item_key)"
        ).fetchall()
        cur.execute("drop table stg_product")
    return dict(rows)


def merge_store_snapshot(
    conn: psycopg.Connection,
    store_pk: int,
    price_date: date,
    prices: dict[int, tuple[int, int | None]],
    source_file: str | None = None,
) -> MergeResult:
    """Merge one store's full price list for price_date. ``prices``: product_id -> (price, unit
    price), both in agorot. Runs in one transaction."""
    res = MergeResult()
    with conn.transaction(), conn.cursor() as cur:
        latest = cur.execute(
            "select max(price_date) from price_load where store_pk = %s", (store_pk,)
        ).fetchone()[0]
        if latest is not None and latest > price_date:
            raise StaleSnapshot(f"store {store_pk}: have {latest}, got older {price_date}")

        cur.execute(
            "create temp table stg_price (product_id integer primary key,"
            " price integer not null, unit_price integer) on commit drop"
        )
        with cur.copy("copy stg_price (product_id, price, unit_price) from stdin") as copy:
            for product_id, (price, unit_price) in prices.items():
                copy.write_row((product_id, price, unit_price))

        args = {"s": store_pk, "d": price_date}
        # Same-day correction: rows that began on D take the new values in place.
        res.corrected = cur.execute(
            """
            update price_history h set price_agorot = t.price, unit_price_agorot = t.unit_price
            from stg_price t
            where h.store_pk = %(s)s and h.product_id = t.product_id and h.valid_to is null
              and h.valid_from = %(d)s
              and (h.price_agorot, h.unit_price_agorot)
                  is distinct from (t.price, t.unit_price)
            """,
            args,
        ).rowcount
        # Same-day rows for products that are no longer in the list are deleted.
        cur.execute(
            """
            delete from price_history h
            where h.store_pk = %(s)s and h.valid_to is null and h.valid_from = %(d)s
              and not exists (select 1 from stg_price t where t.product_id = h.product_id)
            """,
            args,
        )
        # Changed price: close the current row.
        res.changed = cur.execute(
            """
            update price_history h set valid_to = %(d)s
            from stg_price t
            where h.store_pk = %(s)s and h.product_id = t.product_id and h.valid_to is null
              and h.valid_from < %(d)s
              and (h.price_agorot, h.unit_price_agorot)
                  is distinct from (t.price, t.unit_price)
            """,
            args,
        ).rowcount
        # Product gone from the list: close the current row.
        res.removed = cur.execute(
            """
            update price_history h set valid_to = %(d)s
            where h.store_pk = %(s)s and h.valid_to is null and h.valid_from < %(d)s
              and not exists (select 1 from stg_price t where t.product_id = h.product_id)
            """,
            args,
        ).rowcount
        # New products and new prices: insert where no current row is left.
        res.inserted = cur.execute(
            """
            insert into price_history (store_pk, product_id, price_agorot, unit_price_agorot,
                                       valid_from)
            select %(s)s, t.product_id, t.price, t.unit_price, %(d)s
            from stg_price t
            where not exists (
                select 1 from price_history h
                where h.store_pk = %(s)s and h.product_id = t.product_id and h.valid_to is null
            )
            """,
            args,
        ).rowcount
        res.unchanged = len(prices) - res.inserted - res.corrected
        cur.execute(
            """
            insert into price_load (store_pk, price_date, source_file, item_count, changed)
            values (%s, %s, %s, %s, %s)
            on conflict (store_pk, price_date) do update set
                source_file = excluded.source_file, item_count = excluded.item_count,
                changed = price_load.changed + excluded.changed, loaded_at = now()
            """,
            (store_pk, price_date, source_file, len(prices), res.inserted + res.corrected),
        )
        cur.execute("drop table stg_price")
    return res
