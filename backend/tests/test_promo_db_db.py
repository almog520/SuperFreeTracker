"""Promotions, clubs and effective prices, against a real Postgres (TEST_DATABASE_URL)."""

from datetime import date, datetime
from decimal import Decimal

import psycopg
import pytest

from sft.chains import CHAINS
from sft.merge import ProductRow, merge_store_snapshot, upsert_products
from sft.migrate import migrate
from sft.promo_db import StalePromos, cleanup, save_store_promos
from sft.promos import EVERYONE, ClubRule, DealItem, Promo

SHUF = next(c for c in CHAINS if c.key == "shufersal")
D1, D2 = date(2026, 12, 1), date(2026, 12, 2)
MILK, BREAD, EGGS = "7290000000015", "7290000000022", "7290000000039"
CARD = (2, "מועדון אשראי של הקמעונאי")


@pytest.fixture
def conn(db_url):
    with psycopg.connect(db_url) as c:
        migrate(c)
        c.execute("insert into chain values ('shufersal', 'Shufersal', 'שופרסל', null, 'direct')")
        c.execute("insert into store (chain_key, branch_code) values ('shufersal', '1')")
        c.execute("insert into store (chain_key, branch_code) values ('shufersal', '2')")
        ids = upsert_products(
            c,
            [
                ProductRow("0" + MILK, "0" + MILK, "shufersal", "חלב"),
                ProductRow("0" + BREAD, "0" + BREAD, "shufersal", "לחם"),
                ProductRow("0" + EGGS, "0" + EGGS, "shufersal", "ביצים"),
            ],
        )
        c.commit()
        prices = {ids["0" + MILK]: (790, None), ids["0" + BREAD]: (1000, None),
                  ids["0" + EGGS]: (1290, None)}  # fmt: skip
        for store in (1, 2):
            merge_store_snapshot(c, store, D1, prices, "f.xml")
        c.ids = ids
        yield c


def promo(pid, items, club=EVERYONE, basket=None, priced=True, **kw):
    return Promo(
        pid, f"deal {pid}", kw.get("starts"), kw.get("ends"), club, basket, None, priced,
        None if priced else "coupon", items,
    )  # fmt: skip


def eff(conn, store=1, clubs=(), basket=0):
    rows = conn.execute(
        "select p.item_key, e.effective_agorot from effective_prices(%s, %s, %s) e"
        " join product p using (product_id)",
        (store, list(clubs), basket),
    ).fetchall()
    return {k[1:]: v for k, v in rows}


def club_id(conn, label):
    return conn.execute("select club_id from club where label = %s", (label,)).fetchone()[0]


def test_everyone_fixed_price_and_n_for_total(conn):
    stats = save_store_promos(
        conn, SHUF, 1, D1,
        [
            promo("A", [DealItem(MILK, Decimal(1), unit_price_agorot=590)]),
            promo("B", [DealItem(BREAD, Decimal(2), unit_price_agorot=800)]),
        ],
    )  # fmt: skip
    assert stats["promotions"] == 2 and stats["items"] == 2
    assert eff(conn) == {MILK: 590, BREAD: 800, EGGS: 1290}
    assert eff(conn, store=2) == {MILK: 790, BREAD: 1000, EGGS: 1290}  # not linked to branch 2


def test_percent_off(conn):
    save_store_promos(
        conn, SHUF, 1, D1, [promo("P", [DealItem(EGGS, Decimal(1), None, Decimal(25))])]
    )
    assert eff(conn)[EGGS] == 968  # 12.90 * 0.75 = 9.675 -> 9.68


def test_club_deal_only_for_members(conn):
    save_store_promos(
        conn, SHUF, 1, D1,
        [promo("C", [DealItem(MILK, Decimal(1), 500)], club=ClubRule((CARD,)))],
    )  # fmt: skip
    card = club_id(conn, CARD[1])
    name = conn.execute("select name_en from club where club_id = %s", (card,)).fetchone()[0]
    assert name == "Shufersal credit card"  # from seed/clubs.json
    assert eff(conn)[MILK] == 790
    assert eff(conn, clubs=[card])[MILK] == 500


def test_min_basket_other_condition_unpriced_and_not_cheaper(conn):
    save_store_promos(
        conn, SHUF, 1, D1,
        [
            promo("M", [DealItem(MILK, Decimal(1), 400)], basket=10000),
            promo("O", [DealItem(BREAD, Decimal(1), 100)], club=ClubRule((), True)),
            promo("U", [DealItem(EGGS, Decimal(1), 100)], priced=False),
            promo("X", [DealItem(EGGS, Decimal(1), 1500)]),  # dearer than regular: not a deal
        ],
    )  # fmt: skip
    assert eff(conn) == {MILK: 790, BREAD: 1000, EGGS: 1290}
    assert eff(conn, basket=10000)[MILK] == 400


def test_expired_and_future_promotions_ignored(conn):
    save_store_promos(
        conn, SHUF, 1, D1,
        [
            promo("E", [DealItem(MILK, Decimal(1), 500)], ends=datetime(2020, 1, 1)),
            promo("F", [DealItem(BREAD, Decimal(1), 500)], starts=datetime(2099, 1, 1)),
        ],
    )  # fmt: skip
    assert eff(conn) == {MILK: 790, BREAD: 1000, EGGS: 1290}


def test_cheapest_deal_wins(conn):
    save_store_promos(
        conn, SHUF, 1, D1,
        [promo("A", [DealItem(MILK, Decimal(1), 600)]),
         promo("B", [DealItem(MILK, Decimal(1), 550)])],
    )  # fmt: skip
    assert eff(conn)[MILK] == 550


def test_next_day_replaces_branch_links_and_updates_promo(conn):
    save_store_promos(conn, SHUF, 1, D1, [promo("A", [DealItem(MILK, Decimal(1), 600)])])
    save_store_promos(conn, SHUF, 2, D1, [promo("A", [DealItem(MILK, Decimal(1), 600)])])
    save_store_promos(conn, SHUF, 1, D2, [promo("B", [DealItem(BREAD, Decimal(1), 700)])])
    assert eff(conn) == {MILK: 790, BREAD: 700, EGGS: 1290}
    assert eff(conn, store=2)[MILK] == 600  # branch 2 still runs A
    # A promotion's terms can change; the newest file wins.
    save_store_promos(conn, SHUF, 2, D2, [promo("A", [DealItem(MILK, Decimal(1), 650)])])
    assert eff(conn, store=2)[MILK] == 650
    n = conn.execute("select count(*) from promotion").fetchone()[0]
    assert n == 2


def test_unknown_items_skipped_and_cleanup(conn):
    stats = save_store_promos(
        conn, SHUF, 1, D1,
        [promo("A", [DealItem(MILK, Decimal(1), 600), DealItem("12345", Decimal(1), 100)],
               ends=datetime(2026, 12, 3))],
    )  # fmt: skip
    assert stats["items"] == 1 and stats["unknown_items"] == 1
    save_store_promos(conn, SHUF, 1, D2, [])
    assert cleanup(conn, date(2026, 12, 5)) == 0  # ended less than a week ago
    assert cleanup(conn, date(2026, 12, 20)) == 1
    assert conn.execute("select count(*) from promotion_item").fetchone()[0] == 0


def test_each_branch_is_committed(conn):
    save_store_promos(conn, SHUF, 1, D1, [promo("A", [DealItem(MILK, Decimal(1), 600)])])
    conn.execute("select 1")
    conn.rollback()  # a later chain failing must not undo earlier branches
    assert eff(conn)[MILK] == 600


def test_older_file_is_refused_and_unchanged_rows_not_rewritten(conn):
    save_store_promos(conn, SHUF, 1, D2, [promo("A", [DealItem(MILK, Decimal(1), 600)])])
    with pytest.raises(StalePromos):
        save_store_promos(conn, SHUF, 1, D1, [])
    assert eff(conn)[MILK] == 600

    def xmins():
        return conn.execute(
            "select (select xmin::text from promotion), (select xmin::text from promotion_item),"
            " (select xmin::text from promotion_store)"
        ).fetchone()

    before = xmins()
    save_store_promos(conn, SHUF, 1, D2, [promo("A", [DealItem(MILK, Decimal(1), 600)])])
    assert xmins() == before  # same day, same terms: nothing rewritten
    loads = conn.execute("select promo_date, promo_count from promo_load").fetchall()
    assert loads == [(D2, 1)]
