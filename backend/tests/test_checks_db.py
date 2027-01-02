"""Data checks, against a real Postgres (TEST_DATABASE_URL)."""

from datetime import date

import psycopg
import pytest

from sft import checks
from sft.chains import CHAINS
from sft.checks import check_chain, check_database

SHUF = next(c for c in CHAINS if c.key == "shufersal")
TODAY = date(2026, 12, 13)


@pytest.fixture
def conn(db_url):
    from sft.migrate import migrate

    with psycopg.connect(db_url) as c:
        migrate(c)
        c.execute("insert into chain values ('shufersal', 'Shufersal', 'שופרסל', null, 'direct')")
        for code in ("1", "2"):
            c.execute(
                "insert into store (chain_key, branch_code, in_area, is_active, lat, lon)"
                " values ('shufersal', %s, true, true, 32, 34.8)",
                (code,),
            )
        c.execute("insert into product (item_key, name_he) values ('x', 'חלב')")
        c.commit()
        yield c


def load(conn, store, day, items, changed=0):
    conn.execute(
        "insert into price_load (store_pk, price_date, item_count, changed) values (%s,%s,%s,%s)",
        (store, day, items, changed),
    )


def promo_seen(conn, store, day):
    conn.execute(
        "insert into promo_load (store_pk, promo_date, promo_count) values (%s, %s, 1)",
        (store, day),
    )


def messages(findings, level):
    return [f.message for f in findings if f.level == level]


def test_healthy_chain_has_no_findings(conn):
    for s in (1, 2):
        load(conn, s, date(2026, 12, 12), 1000)
        load(conn, s, TODAY, 990, changed=20)
        promo_seen(conn, s, TODAY)
    assert check_chain(conn, SHUF, TODAY) == []


def test_stale_chain_is_an_error_and_stale_branch_a_warning(conn):
    load(conn, 1, date(2026, 12, 1), 1000)
    load(conn, 2, TODAY, 1000)
    promo_seen(conn, 1, TODAY)
    promo_seen(conn, 2, TODAY)
    found = check_chain(conn, SHUF, TODAY)
    assert messages(found, "error") == []  # 1 of 2 fresh = 50%: not below the limit
    assert any("1 branches without prices" in m for m in messages(found, "warning"))
    conn.execute("delete from price_load where store_pk = 2")
    errors = messages(check_chain(conn, SHUF, TODAY), "error")
    assert any("only 0 of 1" in m for m in errors)  # branch 2 never published: not counted


def test_branches_that_never_published_are_a_warning_not_an_error(conn):
    load(conn, 1, TODAY, 1000)  # branch 2 has never had a price file
    promo_seen(conn, 1, TODAY)
    found = check_chain(conn, SHUF, TODAY)
    assert messages(found, "error") == []
    assert any("1 in-area branches have never published" in m for m in messages(found, "warning"))


def test_item_count_collapse_and_many_changes(conn):
    load(conn, 1, date(2026, 12, 12), 1000)
    load(conn, 1, TODAY, 300, changed=290)
    load(conn, 2, TODAY, 1000)
    promo_seen(conn, 1, TODAY)
    promo_seen(conn, 2, TODAY)
    found = check_chain(conn, SHUF, TODAY)
    assert any("300 items, down from a typical 1,000" in m for m in messages(found, "error"))
    assert any("290 of 300 prices changed" in m for m in messages(found, "warning"))


def test_short_list_stays_an_error_until_it_is_the_usual_size(conn):
    for day in range(1, 8):
        load(conn, 1, date(2026, 12, day), 1000)
    flagged = {}
    for day in range(8, 14):
        load(conn, 1, date(2026, 12, day), 140)
        load(conn, 2, date(2026, 12, day), 1000)
        errors = messages(check_chain(conn, SHUF, date(2026, 12, day)), "error")
        flagged[day] = any("140 items, down from a typical 1,000" in m for m in errors)
    # On day 12, 4 of the 7 days before have the short list: it is the usual size now.
    assert flagged == {8: True, 9: True, 10: True, 11: True, 12: False, 13: False}


def test_one_odd_list_does_not_flag_the_normal_list_after_it(conn):
    for day, items in ((10, 1000), (11, 1000), (12, 5000), (13, 1000)):
        load(conn, 1, date(2026, 12, day), items)
    load(conn, 2, TODAY, 1000)
    promo_seen(conn, 1, TODAY)
    assert messages(check_chain(conn, SHUF, TODAY), "error") == []


def test_typical_size_falls_back_to_the_previous_list_after_a_gap(conn):
    load(conn, 1, date(2026, 12, 1), 1000)
    load(conn, 1, TODAY, 300)
    load(conn, 2, TODAY, 1000)
    errors = messages(check_chain(conn, SHUF, TODAY), "error")
    assert any("300 items, down from a typical 1,000" in m for m in errors)


def test_missing_promotions_and_unlocated_branches(conn):
    load(conn, 1, TODAY, 1000)
    load(conn, 2, TODAY, 1000)
    conn.execute(
        "insert into store (chain_key, branch_code, is_active) values ('shufersal', '9', true)"
    )
    found = check_chain(conn, SHUF, TODAY)
    assert any("no branch has promotions" in m for m in messages(found, "error"))
    assert any("1 active branches have no location" in m for m in messages(found, "warning"))


def test_price_outliers(conn):
    load(conn, 1, TODAY, 1)
    load(conn, 2, TODAY, 1)
    promo_seen(conn, 1, TODAY)
    promo_seen(conn, 2, TODAY)
    conn.execute(
        "insert into price_history (store_pk, product_id, price_agorot, valid_from)"
        " select 1, product_id, 5, %s from product",
        (TODAY,),
    )
    assert any("below ₪0.10" in m for m in messages(check_chain(conn, SHUF, TODAY), "warning"))


def test_database_size(conn, monkeypatch):
    assert check_database(conn) == []
    monkeypatch.setattr(checks, "DB_WARN_MB", 0)
    assert check_database(conn)[0].level == "warning"
    monkeypatch.setattr(checks, "DB_ERROR_MB", 0)
    assert check_database(conn)[0].level == "error"


def test_known_issue_turns_a_chains_errors_into_warnings(conn, monkeypatch):
    from dataclasses import replace

    broken = replace(SHUF, known_issue="portal rejects the login")
    monkeypatch.setattr(checks, "CHAINS", (broken,))
    monkeypatch.setattr(checks, "check_database", lambda c: [])
    for s in (1, 2):
        load(conn, s, date(2026, 12, 1), 1000)  # stale: would be an error
    found = checks.run_checks(conn, TODAY)
    assert messages(found, "error") == []
    assert "known issue: portal rejects the login" in messages(found, "warning")
    assert any("prices from the last 2 days" in m for m in messages(found, "warning"))


def test_held_list_is_an_error_until_its_file_is_old(conn):
    for s in (1, 2):
        load(conn, s, date(2026, 12, 12), 1000)
        promo_seen(conn, s, TODAY)
    conn.execute(
        "insert into price_hold (store_pk, price_date, item_count) values (1, %s, 140)", (TODAY,)
    )
    errors = messages(check_chain(conn, SHUF, TODAY), "error")
    assert errors == [
        "branch 1: list of 2026-12-13 has 140 items, down from 1,000;"
        " still showing prices of 2026-12-12"
    ]
    later = messages(check_chain(conn, SHUF, date(2026, 12, 16)), "error")
    assert not any("still showing" in m for m in later)


def test_branch_that_stopped_selling_is_a_warning_not_an_error(conn):
    conn.execute(
        "insert into store (chain_key, branch_code, in_area, is_active, lat, lon)"
        " values ('shufersal', '3', true, true, 32, 34.8)"
    )
    load(conn, 1, date(2026, 12, 12), 1000)
    load(conn, 1, TODAY, 100)
    for s in (2, 3):
        load(conn, s, TODAY, 1000)
        promo_seen(conn, s, TODAY)
    conn.execute("update store set no_sales_since = '2026-12-01' where store_pk = 1")
    found = check_chain(conn, SHUF, TODAY)
    assert messages(found, "error") == []
    assert messages(found, "warning") == [
        "branch 1: no sales since 2026-12-01, so it is hidden in the app"
    ]


def test_many_branches_without_sales_is_an_error(conn):
    for s in (1, 2):
        load(conn, s, TODAY, 1000)
    conn.execute("update store set no_sales_since = '2026-12-01'")
    errors = messages(check_chain(conn, SHUF, TODAY), "error")
    assert errors == ["2 of 2 branches with prices are hidden for having no sales"]
