"""SCD type 2 merge of daily prices, against a real Postgres (TEST_DATABASE_URL)."""

from datetime import date

import psycopg
import pytest

from sft.merge import (
    MergeResult,
    ProductRow,
    StaleSnapshot,
    merge_store_snapshot,
    to_agorot,
    upsert_products,
)
from sft.migrate import migrate

D1, D2, D3, D4 = date(2026, 12, 1), date(2026, 12, 2), date(2026, 12, 3), date(2026, 12, 4)


@pytest.fixture
def conn(db_url):
    with psycopg.connect(db_url) as c:
        migrate(c)
        c.execute("insert into chain values ('shufersal', 'Shufersal', 'שופרסל', null, 'direct')")
        c.execute("insert into store (chain_key, branch_code) values ('shufersal', '1')")
        c.execute("insert into store (chain_key, branch_code) values ('shufersal', '2')")
        c.commit()
        yield c


@pytest.fixture
def ids(conn):
    rows = [
        ProductRow("07290000000011", "07290000000011", None, "חלב 3%"),
        ProductRow("07290000000028", "07290000000028", None, "לחם אחיד"),
        ProductRow("07290000000035", "07290000000035", None, "ביצים L"),
    ]
    m = upsert_products(conn, rows)
    conn.commit()
    return [m[r.item_key] for r in rows]


def history(conn, store=1, product=None):
    sql = (
        "select product_id, price_agorot, valid_from, valid_to from price_history"
        " where store_pk = %s" + (" and product_id = %s" if product else "") + " order by 1, 3"
    )
    return conn.execute(sql, (store, product) if product else (store,)).fetchall()


def test_to_agorot():
    assert to_agorot("7.90") == 790
    assert to_agorot(6.9) == 690
    assert to_agorot("0.005") == 1
    assert to_agorot(None) is None and to_agorot("") is None and to_agorot("abc") is None


def test_first_load_inserts_everything(conn, ids):
    milk, bread, eggs = ids
    r = merge_store_snapshot(conn, 1, D1, {milk: (790, 79), bread: (690, None)})
    assert r == MergeResult(inserted=2)
    assert history(conn) == [(milk, 790, D1, None), (bread, 690, D1, None)]


def test_same_price_next_day_writes_nothing(conn, ids):
    milk, bread, _ = ids
    merge_store_snapshot(conn, 1, D1, {milk: (790, 79), bread: (690, None)})
    r = merge_store_snapshot(conn, 1, D2, {milk: (790, 79), bread: (690, None)})
    assert r == MergeResult(unchanged=2)
    assert len(history(conn)) == 2


def test_the_plan_example_200_days_then_a_drop_is_two_rows(conn, ids):
    milk = ids[0]
    merge_store_snapshot(conn, 1, D1, {milk: (790, None)})
    for day in range(2, 30):
        merge_store_snapshot(conn, 1, date(2026, 12, day), {milk: (790, None)})
    merge_store_snapshot(conn, 1, date(2026, 12, 30), {milk: (690, None)})
    assert history(conn, product=milk) == [
        (milk, 790, D1, date(2026, 12, 30)),
        (milk, 690, date(2026, 12, 30), None),
    ]


def test_price_change_closes_old_row_and_opens_new(conn, ids):
    milk, bread, _ = ids
    merge_store_snapshot(conn, 1, D1, {milk: (790, None), bread: (690, None)})
    r = merge_store_snapshot(conn, 1, D2, {milk: (690, None), bread: (690, None)})
    assert r == MergeResult(inserted=1, changed=1, unchanged=1)
    assert history(conn, product=milk) == [(milk, 790, D1, D2), (milk, 690, D2, None)]


def test_price_goes_back_up_is_a_third_row(conn, ids):
    milk = ids[0]
    merge_store_snapshot(conn, 1, D1, {milk: (790, None)})
    merge_store_snapshot(conn, 1, D2, {milk: (690, None)})
    merge_store_snapshot(conn, 1, D3, {milk: (790, None)})
    assert history(conn, product=milk) == [
        (milk, 790, D1, D2),
        (milk, 690, D2, D3),
        (milk, 790, D3, None),
    ]


def test_unit_price_change_alone_also_versions(conn, ids):
    milk = ids[0]
    merge_store_snapshot(conn, 1, D1, {milk: (790, 79)})
    r = merge_store_snapshot(conn, 1, D2, {milk: (790, 80)})
    assert r.changed == 1 and r.inserted == 1


def test_missing_product_is_closed_and_comes_back_as_new_row(conn, ids):
    milk, bread, _ = ids
    merge_store_snapshot(conn, 1, D1, {milk: (790, None), bread: (690, None)})
    r = merge_store_snapshot(conn, 1, D2, {milk: (790, None)})
    assert r == MergeResult(removed=1, unchanged=1)
    merge_store_snapshot(conn, 1, D3, {milk: (790, None), bread: (690, None)})
    assert history(conn, product=bread) == [(bread, 690, D1, D2), (bread, 690, D3, None)]


def test_new_product_later(conn, ids):
    milk, _, eggs = ids
    merge_store_snapshot(conn, 1, D1, {milk: (790, None)})
    r = merge_store_snapshot(conn, 1, D2, {milk: (790, None), eggs: (1290, None)})
    assert r == MergeResult(inserted=1, unchanged=1)


def test_rerunning_the_same_day_is_idempotent(conn, ids):
    milk, bread, _ = ids
    snap = {milk: (790, None), bread: (690, None)}
    merge_store_snapshot(conn, 1, D1, snap)
    merge_store_snapshot(conn, 1, D2, {milk: (690, None), bread: (690, None)})
    before = history(conn)
    r = merge_store_snapshot(conn, 1, D2, {milk: (690, None), bread: (690, None)})
    assert r == MergeResult(unchanged=2)
    assert history(conn) == before


def test_same_day_correction_updates_in_place(conn, ids):
    milk, bread, _ = ids
    merge_store_snapshot(conn, 1, D1, {milk: (790, None), bread: (690, None)})
    merge_store_snapshot(conn, 1, D2, {milk: (690, None), bread: (690, None)})
    # A later file the same day says milk is 650 and bread is gone.
    r = merge_store_snapshot(conn, 1, D2, {milk: (650, None)})
    assert r.corrected == 1 and r.removed == 1
    assert history(conn, product=milk) == [(milk, 790, D1, D2), (milk, 650, D2, None)]
    assert history(conn, product=bread) == [(bread, 690, D1, D2)]


def test_older_day_is_refused_and_writes_nothing(conn, ids):
    milk = ids[0]
    merge_store_snapshot(conn, 1, D3, {milk: (790, None)})
    before = history(conn)
    with pytest.raises(StaleSnapshot):
        merge_store_snapshot(conn, 1, D2, {milk: (100, None)})
    assert history(conn) == before


def test_stores_are_independent(conn, ids):
    milk = ids[0]
    merge_store_snapshot(conn, 1, D1, {milk: (790, None)})
    merge_store_snapshot(conn, 2, D1, {milk: (750, None)})
    merge_store_snapshot(conn, 2, D2, {})  # store 2 empty list: closes only its own row
    assert history(conn, store=1) == [(milk, 790, D1, None)]
    assert history(conn, store=2) == [(milk, 750, D1, D2)]


def test_one_current_row_per_store_product(conn, ids):
    milk = ids[0]
    for d, p in [(D1, 790), (D2, 690), (D3, 790), (D4, 650)]:
        merge_store_snapshot(conn, 1, d, {milk: (p, None)})
    current = conn.execute(
        "select count(*) from price_history where store_pk = 1 and valid_to is null"
    ).fetchone()[0]
    assert current == 1
    assert conn.execute("select price from current_price").fetchone()[0] == pytest.approx(6.5)


def test_price_load_log(conn, ids):
    milk = ids[0]
    merge_store_snapshot(conn, 1, D1, {milk: (790, None)}, source_file="PriceFull-1.gz")
    row = conn.execute("select price_date, source_file, item_count from price_load").fetchone()
    assert row == (D1, "PriceFull-1.gz", 1)


def test_upsert_products_fills_blanks_but_keeps_first_name(conn):
    first = upsert_products(conn, [ProductRow("07290000000042", "07290000000042", None, "קפה")])
    again = upsert_products(
        conn,
        [ProductRow("07290000000042", "07290000000042", None, "קפה נמס", manufacturer="עלית")],
    )
    assert first == again
    row = conn.execute(
        "select name_he, manufacturer from product where item_key = '07290000000042'"
    ).fetchone()
    assert row == ("קפה", "עלית")


def test_upsert_products_does_not_rewrite_rows_with_nothing_new(conn):
    row = ProductRow("07290000000059", "07290000000059", None, "מלח")  # no details at all
    upsert_products(conn, [row])
    conn.commit()
    before = conn.execute("select xmin from product where item_key = %s", (row.item_key,))
    before = before.fetchone()[0]
    upsert_products(conn, [row])  # the same blanks again: nothing to fill
    conn.commit()
    after = conn.execute("select xmin from product where item_key = %s", (row.item_key,))
    assert after.fetchone()[0] == before  # same row version, so no dead tuple was left behind
