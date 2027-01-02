"""Data checks run after each daily load. Errors fail the workflow (GitHub then emails the
owner); warnings are listed in the report.

Every limit is a named constant below, so a check that fires can be read and tuned in one place.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date

import psycopg

from sft.chains import CHAINS

# Days a branch's newest prices may lag behind today. Kaggle chains lag 1 to 2 days by nature.
MAX_LAG_DAYS = {"direct": 2, "kaggle": 4}
MAX_STOPPED_SHARE = 0.5  # error when more of a chain's in-area branches seem to have no sales
MIN_FRESH_SHARE = 0.5  # error when fewer of a chain's in-area branches are fresh
MIN_ITEM_RATIO = 0.5  # error when a branch's newest list has under half its typical items
TYPICAL_DAYS = 7  # "typical" is the median list size over this many days before the newest list
MAX_CHANGED_SHARE = 0.4  # warning when more of a branch's prices change in one day
MIN_PRICE_AGOROT, MAX_PRICE_AGOROT = 10, 300_000  # ₪0.10 .. ₪3,000: outside is suspicious
MAX_OUTLIER_SHARE = 0.001  # warning above 0.1% of a chain's current prices
DB_WARN_MB, DB_ERROR_MB = 800, 950  # Neon free plan: 1 GB per project (plan, Dec 2026)


@dataclass(frozen=True)
class Finding:
    level: str  # "error" or "warning"
    chain: str  # chain key, or "" for the whole database
    message: str


def run_checks(conn: psycopg.Connection, today: date) -> list[Finding]:
    out: list[Finding] = []
    for chain in CHAINS:
        found = check_chain(conn, chain, today)
        if chain.known_issue:
            # A source problem we already know about: report it, but don't fail the workflow.
            found = [Finding("warning", chain.key, f"known issue: {chain.known_issue}")] + [
                Finding("warning", f.chain, f.message) for f in found
            ]
        out += found
    out += check_database(conn)
    return out


def check_chain(conn, chain, today: date) -> list[Finding]:
    out = []

    def err(msg):
        out.append(Finding("error", chain.key, msg))

    def warn(msg):
        out.append(Finding("warning", chain.key, msg))

    lag = MAX_LAG_DAYS[chain.source]
    rows = conn.execute(
        """
        select s.store_pk, s.branch_code, s.name, l.price_date, l.item_count, l.changed,
               coalesce(typical.items, prev.item_count), prev.item_count
        from store s
        left join lateral (
            select price_date, item_count, changed from price_load
            where store_pk = s.store_pk order by price_date desc limit 1
        ) l on true
        left join lateral (
            select item_count from price_load
            where store_pk = s.store_pk and price_date < l.price_date
            order by price_date desc limit 1
        ) prev on true
        -- The day before is not enough: a short list published two days running would look normal
        -- on the second day. The median also stops the error once a new size has become usual.
        left join lateral (
            select percentile_disc(0.5) within group (order by item_count) as items
            from price_load
            where store_pk = s.store_pk and price_date < l.price_date
              and price_date >= l.price_date - %s::int
        ) typical on true
        where s.chain_key = %s and s.in_area and s.is_active
        order by s.branch_code
        """,
        (TYPICAL_DAYS, chain.key),
    ).fetchall()
    if not rows:
        return out
    # Branches that stopped selling are hidden in the app, so their shrinking or missing files
    # are not errors. Many at once more likely means the chain's sale dates are wrong.
    stopped = conn.execute(
        "select store_pk, branch_code, name, no_sales_since from store where chain_key = %s"
        " and in_area and is_active and no_sales_since is not null order by branch_code",
        (chain.key,),
    ).fetchall()
    for _pk, code, name, since in stopped:
        label = f"branch {code} {name or ''}".strip()
        warn(f"{label}: no sales since {since}, so it is hidden in the app")
    with_prices = sum(r[3] is not None for r in rows)
    if len(stopped) > MAX_STOPPED_SHARE * with_prices:
        err(f"{len(stopped)} of {with_prices} branches with prices are hidden for having no sales")
    stopped_pks = {r[0] for r in stopped}
    rows = [r for r in rows if r[0] not in stopped_pks]
    if not rows:
        return out
    # Branches that have never had a price file (e.g. 20 Fresh Market branches publish none)
    # are reported, but don't count: only branches that stopped publishing are an error.
    never = [r for r in rows if r[3] is None]
    published = [r for r in rows if r[3] is not None]
    fresh = [r for r in published if (today - r[3]).days <= lag]
    stale = [r for r in rows if r not in fresh]
    if published and len(fresh) < MIN_FRESH_SHARE * len(published):
        err(
            f"only {len(fresh)} of {len(published)} in-area branches that publish prices have"
            f" prices from the last {lag} days"
        )
    if never:
        warn(f"{len(never)} in-area branches have never published a price file")
    if stale:
        names = ", ".join(f"{r[1]} ({r[3] or 'never'})" for r in stale[:12])
        warn(f"{len(stale)} branches without prices from the last {lag} days: {names}")
    for _pk, code, name, _day, items, changed, typical, prev in rows:
        if items is not None and typical and items < MIN_ITEM_RATIO * typical:
            label = f"branch {code} {name or ''}".strip()
            err(f"{label}: {items:,} items, down from a typical {typical:,}")
        if items and prev and changed > MAX_CHANGED_SHARE * items:
            warn(f"branch {code}: {changed:,} of {items:,} prices changed in one day")

    held = conn.execute(
        """
        select s.branch_code, s.name, h.price_date, h.item_count, l.price_date, l.item_count
        from price_hold h join store s using (store_pk)
        join lateral (
            select price_date, item_count from price_load
            where store_pk = s.store_pk order by price_date desc limit 1
        ) l on true
        where s.chain_key = %s and s.in_area and s.is_active and s.no_sales_since is null
          and h.price_date >= %s::date - %s
        order by s.branch_code
        """,
        (chain.key, today, lag),
    ).fetchall()
    for code, name, day, items, kept_day, kept in held:
        label = f"branch {code} {name or ''}".strip()
        err(
            f"{label}: list of {day} has {items:,} items, down from {kept:,};"
            f" still showing prices of {kept_day}"
        )

    total, outliers = conn.execute(
        """
        select count(*), count(*) filter (where h.price_agorot < %s or h.price_agorot > %s)
        from price_history h join store s using (store_pk)
        where s.chain_key = %s and s.in_area and h.valid_to is null
        """,
        (MIN_PRICE_AGOROT, MAX_PRICE_AGOROT, chain.key),
    ).fetchone()
    if total and outliers > MAX_OUTLIER_SHARE * total:
        warn(f"{outliers:,} of {total:,} current prices are below ₪0.10 or above ₪3,000")

    no_promo = conn.execute(
        """
        select count(*) from store s
        where s.chain_key = %s and s.in_area and s.is_active and s.no_sales_since is null
          and not exists (
            select 1 from promo_load pl
            where pl.store_pk = s.store_pk and pl.promo_date >= %s::date - %s)
        """,
        (chain.key, today, lag),
    ).fetchone()[0]
    if no_promo == len(rows):
        err(f"no branch has promotions from the last {lag} days")
    elif no_promo:
        warn(f"{no_promo} of {len(rows)} branches have no promotions from the last {lag} days")

    unlocated = conn.execute(
        "select count(*) from store where chain_key = %s and is_active and not is_online"
        " and lat is null",
        (chain.key,),
    ).fetchone()[0]
    if unlocated:
        warn(f"{unlocated} active branches have no location, so they may be in the area unseen")
    return out


def check_database(conn) -> list[Finding]:
    mb = conn.execute("select pg_database_size(current_database()) / 1048576").fetchone()[0]
    if mb >= DB_ERROR_MB:
        return [Finding("error", "", f"database is {mb} MB, near Neon's free 1 GB limit")]
    if mb >= DB_WARN_MB:
        return [Finding("warning", "", f"database is {mb} MB of Neon's free 1 GB")]
    return []
