"""Write promotions and clubs to the database.

Promotions are stored once per chain (keyed by the chain's promotion id) and linked to every
branch that publishes them. Each load replaces a branch's links with its newest PromoFull.
"""

from __future__ import annotations

import json
from datetime import date
from pathlib import Path

import psycopg

from sft.chains import Chain
from sft.promos import Promo, item_key


class StalePromos(Exception):
    """A branch's promotion file is older than the one already loaded."""


CLUB_SEED = Path(__file__).resolve().parents[2] / "seed" / "clubs.json"


def _club_meta() -> dict:
    data = json.loads(CLUB_SEED.read_text(encoding="utf-8"))
    return {k: v for k, v in data.items() if not k.startswith("_")}


def ensure_clubs(conn: psycopg.Connection, chain: Chain, promos: list[Promo]) -> dict:
    """Create clubs seen in these promotions; return (type, label) -> club_id."""
    wanted = {c for p in promos for c in p.club.clubs}
    meta = _club_meta()
    out = {}
    for club_type, label in sorted(wanted):
        m = meta.get(f"{chain.key}|{label}", {})
        row = conn.execute(
            """
            insert into club (chain_key, club_type, label, name_he, name_en, is_public,
                              join_info_he, join_info_en)
            values (%s, %s, %s, %s, %s, %s, %s, %s)
            on conflict (chain_key, label) do update set
                name_he = excluded.name_he, name_en = excluded.name_en,
                is_public = excluded.is_public, join_info_he = excluded.join_info_he,
                join_info_en = excluded.join_info_en
            returning club_id
            """,
            (
                chain.key, club_type, label,
                m.get("name_he") or f"{chain.name_he}: {label}",
                m.get("name_en") or f"{chain.name_en} club ({label})",
                m.get("is_public", True), m.get("join_info_he"), m.get("join_info_en"),
            ),
        ).fetchone()  # fmt: skip
        out[(club_type, label)] = row[0]
    return out


def save_store_promos(
    conn: psycopg.Connection,
    chain: Chain,
    store_pk: int,
    day: date,
    promos: list[Promo],
    source_file: str | None = None,
) -> dict:
    """Upsert one branch's promotions for ``day`` and replace its links, and commit."""
    if conn.info.transaction_status != psycopg.pq.TransactionStatus.IDLE:
        conn.commit()  # so this branch is its own transaction, kept even if a later one fails
    stats = {"promotions": 0, "priced": 0, "club_only": 0, "items": 0, "unknown_items": 0}
    latest = conn.execute(
        "select max(promo_date) from promo_load where store_pk = %s", (store_pk,)
    ).fetchone()[0]
    conn.commit()
    if latest is not None and latest > day:
        raise StalePromos(f"store {store_pk}: have promotions of {latest}, got older {day}")
    with conn.transaction(), conn.cursor() as cur:
        clubs = ensure_clubs(conn, chain, promos)
        cur.execute(
            "create temp table stg_promo (promotion_id text primary key, description text,"
            " starts_at timestamp, ends_at timestamp, club_any integer[],"
            " other_condition boolean, min_basket_agorot integer, max_qty numeric(10,3),"
            " is_priced boolean, reason_unpriced text) on commit drop"
        )
        cur.execute(
            "create temp table stg_item (promotion_id text, item_key text, min_qty numeric(10,3),"
            " unit_price_agorot integer, discount_pct numeric(5,2)) on commit drop"
        )
        seen = set()
        with cur.copy(
            "copy stg_promo (promotion_id, description, starts_at, ends_at, club_any,"
            " other_condition, min_basket_agorot, max_qty, is_priced, reason_unpriced)"
            " from stdin"
        ) as copy:
            for p in promos:
                if not p.promotion_id or p.promotion_id in seen:
                    continue
                seen.add(p.promotion_id)
                club_any = [clubs[c] for c in p.club.clubs]
                copy.write_row(
                    (
                        p.promotion_id, p.description, p.starts_at, p.ends_at, club_any,
                        p.club.other_condition, p.min_basket_agorot, p.max_qty, p.is_priced,
                        p.reason_unpriced,
                    )
                )  # fmt: skip
                stats["promotions"] += 1
                stats["priced"] += p.is_priced
                stats["club_only"] += bool(club_any)
        with cur.copy(
            "copy stg_item (promotion_id, item_key, min_qty, unit_price_agorot, discount_pct)"
            " from stdin"
        ) as copy:
            for p in promos:
                for it in p.items:
                    copy.write_row(
                        (
                            p.promotion_id, item_key(chain, it.item_code), it.min_qty,
                            it.unit_price_agorot, it.discount_pct,
                        )
                    )  # fmt: skip
        args = {"c": chain.key, "s": store_pk, "d": day}
        cur.execute(
            """
            insert into promotion (chain_key, promotion_id, description, starts_at, ends_at,
                club_any, other_condition, min_basket_agorot, max_qty, is_priced,
                reason_unpriced, last_seen)
            select %(c)s, promotion_id, description, starts_at, ends_at, club_any,
                   other_condition, min_basket_agorot, max_qty, is_priced, reason_unpriced, %(d)s
            from stg_promo
            on conflict (chain_key, promotion_id) do update set
                description = excluded.description, starts_at = excluded.starts_at,
                ends_at = excluded.ends_at, club_any = excluded.club_any,
                other_condition = excluded.other_condition,
                min_basket_agorot = excluded.min_basket_agorot, max_qty = excluded.max_qty,
                is_priced = excluded.is_priced, reason_unpriced = excluded.reason_unpriced,
                last_seen = greatest(promotion.last_seen, excluded.last_seen)
            where promotion.last_seen < excluded.last_seen
               or (promotion.description, promotion.starts_at, promotion.ends_at,
                   promotion.club_any, promotion.other_condition, promotion.min_basket_agorot,
                   promotion.max_qty, promotion.is_priced, promotion.reason_unpriced)
                  is distinct from
                  (excluded.description, excluded.starts_at, excluded.ends_at,
                   excluded.club_any, excluded.other_condition, excluded.min_basket_agorot,
                   excluded.max_qty, excluded.is_priced, excluded.reason_unpriced)
            """,
            args,
        )
        stats["items"] = cur.execute(
            """
            insert into promotion_item (promo_pk, product_id, min_qty, unit_price_agorot,
                                        discount_pct)
            select distinct on (p.promo_pk, pr.product_id)
                   p.promo_pk, pr.product_id, i.min_qty, i.unit_price_agorot, i.discount_pct
            from stg_item i
            join promotion p on p.chain_key = %(c)s and p.promotion_id = i.promotion_id
            join product pr on pr.item_key = i.item_key
            order by p.promo_pk, pr.product_id, i.unit_price_agorot nulls last
            on conflict (promo_pk, product_id) do update set
                min_qty = excluded.min_qty, unit_price_agorot = excluded.unit_price_agorot,
                discount_pct = excluded.discount_pct
            where (promotion_item.min_qty, promotion_item.unit_price_agorot,
                   promotion_item.discount_pct)
                  is distinct from (excluded.min_qty, excluded.unit_price_agorot,
                                    excluded.discount_pct)
            """,
            args,
        ).rowcount
        unknown = cur.execute(
            "select i.item_key from stg_item i where not exists"
            " (select 1 from product pr where pr.item_key = i.item_key) order by 1"
        ).fetchall()
        stats["unknown_items"] = len(unknown)
        stats["unknown_sample"] = [k for (k,) in unknown[:: max(1, len(unknown) // 5)][:5]]
        cur.execute(
            """
            delete from promotion_store ps
            where ps.store_pk = %(s)s and not exists (
                select 1 from stg_promo t join promotion p
                  on p.chain_key = %(c)s and p.promotion_id = t.promotion_id
                where p.promo_pk = ps.promo_pk)
            """,
            args,
        )
        cur.execute(
            """
            insert into promotion_store (promo_pk, store_pk)
            select p.promo_pk, %(s)s from stg_promo t
            join promotion p on p.chain_key = %(c)s and p.promotion_id = t.promotion_id
            on conflict do nothing
            """,
            args,
        )
        cur.execute(
            """
            insert into promo_load (store_pk, promo_date, source_file, promo_count)
            values (%(s)s, %(d)s, %(f)s, %(n)s)
            on conflict (store_pk, promo_date) do update set source_file = excluded.source_file,
                promo_count = excluded.promo_count, loaded_at = now()
            """,
            args | {"f": source_file, "n": stats["promotions"]},
        )
        cur.execute("drop table stg_promo; drop table stg_item")
    return stats


def cleanup(conn: psycopg.Connection, today: date) -> int:
    """Delete promotions no branch publishes any more and that ended over a week ago."""
    if conn.info.transaction_status != psycopg.pq.TransactionStatus.IDLE:
        conn.commit()
    with conn.transaction():
        return conn.execute(
            """
            delete from promotion p
            where not exists (select 1 from promotion_store ps where ps.promo_pk = p.promo_pk)
              and (p.ends_at is null or p.ends_at < %s::date - 7)
            """,
            (today,),
        ).rowcount
