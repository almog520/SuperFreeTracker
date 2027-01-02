"""End-to-end run of scripts/load_prices.py with fake snapshots, against a real Postgres."""

import importlib.util
from datetime import date
from pathlib import Path

import psycopg

from sft.chains import BY_KEY
from sft.migrate import migrate
from sft.prices import Snapshot, make_line

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "load_prices.py"


def load_script():
    spec = importlib.util.spec_from_file_location("load_prices", SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def seed(db_url):
    with psycopg.connect(db_url) as c:
        migrate(c)
        c.execute("insert into chain values ('shufersal','Shufersal','שופרסל',null,'direct')")
        c.execute("insert into chain values ('victory','Victory','ויקטורי',null,'kaggle')")
        for chain, code, area in [
            ("shufersal", "1", True),
            ("shufersal", "2", True),
            ("shufersal", "3", False),
            ("victory", "5", True),
        ]:
            c.execute(
                "insert into store (chain_key, branch_code, in_area) values (%s, %s, %s)",
                (chain, code, area),
            )


def snap(chain, code, day, items):
    s = Snapshot(code, day, f"PriceFull-{code}-{day}")
    s.lines = [make_line(BY_KEY[chain], c, n, p) for c, n, p in items]
    return s


def test_load_prices_end_to_end(db_url, monkeypatch, tmp_path):
    seed(db_url)
    mod = load_script()
    monkeypatch.setattr(mod, "OUT", tmp_path)
    monkeypatch.setenv("CHAINS", "shufersal,victory")
    asked = {}

    def fake_snapshots(chain, codes, api_holder):
        asked[chain.key] = codes
        d = date(2026, 12, 13)
        if chain.key == "shufersal":
            yield snap("shufersal", "1", d, [("7290000000015", "חלב", "7.90")])
            yield snap(
                "shufersal", "2", d, [("7290000000015", "חלב", "7.50"), ("2001", "עגבניה", "8.90")]
            )
        elif broken:
            raise RuntimeError("portal timed out")
        else:
            yield LookupError("victory branch 5: not in the Kaggle price file")

    broken = False
    monkeypatch.setattr(mod, "snapshots_for", fake_snapshots)
    # Victory's file is not out yet: not a failure (the data checks catch a chain that stays
    # without files).
    assert mod.main() == 0

    assert asked["shufersal"] == {"1", "2"}  # only in-area branches are requested
    with psycopg.connect(db_url) as c:
        assert c.execute("select count(*) from product").fetchone()[0] == 2
        prices = c.execute(
            "select s.branch_code, p.item_key, h.price_agorot from price_history h"
            " join store s using (store_pk) join product p using (product_id) order by 1, 2"
        ).fetchall()
        assert prices == [
            ("1", "07290000000015", 790),
            ("2", "07290000000015", 750),
            ("2", "shufersal:2001", 890),
        ]
    report = (tmp_path / "report.md").read_text(encoding="utf-8")
    assert "| Shufersal | 2/2 | 2026-12-13 |" in report

    broken = True  # Victory's source breaks: the run is marked failed
    assert mod.main() == 1
    assert "not in the Kaggle price file" in report


def test_load_snapshot_retries_a_deadlock(db_url, monkeypatch):
    from datetime import date

    import psycopg
    from psycopg.errors import DeadlockDetected

    from sft import prices
    from sft.chains import BY_KEY
    from sft.migrate import migrate
    from sft.prices import Snapshot, load_snapshot, make_line

    with psycopg.connect(db_url) as conn:
        migrate(conn)
        conn.execute("insert into chain values ('victory', 'Victory', 'ויקטורי', null, 'kaggle')")
        conn.execute("insert into store (chain_key, branch_code) values ('victory', '5')")
        conn.commit()
        snap = Snapshot("5", date(2026, 12, 1), "f.xml")
        snap.lines.append(make_line(BY_KEY["victory"], "7290000000015", "חלב", "7.90", None))
        real, calls = prices.upsert_products, []

        def flaky(c, rows):
            calls.append(1)
            if len(calls) == 1:
                raise DeadlockDetected("deadlock detected")
            return real(c, rows)

        monkeypatch.setattr(prices, "upsert_products", flaky)
        monkeypatch.setattr("time.sleep", lambda s: None)
        assert load_snapshot(conn, 1, snap).inserted == 1
        assert len(calls) == 2


def test_short_list_is_held_for_three_days_then_accepted(db_url):
    from sft.prices import load_snapshot

    seed(db_url)
    full = [(f"72900000{i:05d}", f"מוצר {i}", "5.00") for i in range(10)]
    short = full[:4]

    def day(d, items):
        with psycopg.connect(db_url) as c:  # as in a new daily run
            return load_snapshot(c, 1, snap("shufersal", "1", date(2026, 12, d), items))

    def state():
        with psycopg.connect(db_url) as c:
            current, loaded, held = c.execute(
                "select (select count(*) from price_history where valid_to is null),"
                " (select max(price_date) from price_load),"
                " (select max(price_date) from price_hold)"
            ).fetchone()
            return current, loaded.day, held and held.day

    assert day(10, full).inserted == 10
    assert day(10, short).held  # a second, short file on the same day
    assert state() == (10, 10, 10)
    for d in (11, 12, 13):
        assert day(d, short).held
        assert state() == (10, 10, d)  # the app still shows, and dates, the prices of the 10th
    assert day(14, short).removed == 6  # the prices would be 4 days old: accept the short list
    assert state() == (4, 14, None)
    assert not day(15, short).held  # now the usual size


def test_full_list_ends_a_hold_and_leaves_no_gap_in_the_history(db_url):
    from sft.prices import load_snapshot

    seed(db_url)
    full = [(f"72900000{i:05d}", f"מוצר {i}", "5.00") for i in range(10)]
    with psycopg.connect(db_url) as c:
        for d, items, held in ((10, full, False), (11, full[:4], True), (12, full, False)):
            r = load_snapshot(c, 1, snap("shufersal", "1", date(2026, 12, d), items))
            assert r.held is held
            assert (r.changed, r.removed) == (0, 0)
        assert c.execute("select count(*) from price_hold").fetchone()[0] == 0
        assert c.execute("select count(*), max(valid_to) from price_history").fetchone() == (
            10,
            None,
        )


def test_held_list_is_reported_and_does_not_fail_the_load(db_url, monkeypatch, tmp_path):
    seed(db_url)
    mod = load_script()
    monkeypatch.setattr(mod, "OUT", tmp_path)
    monkeypatch.setenv("CHAINS", "shufersal")
    full = [(f"72900000{i:05d}", f"מוצר {i}", "5.00") for i in range(10)]
    today = {}
    monkeypatch.setattr(
        mod, "snapshots_for", lambda *a: iter([snap("shufersal", "1", today["d"], today["items"])])
    )
    today |= {"d": date(2026, 12, 12), "items": full}
    assert mod.main() == 0
    today |= {"d": date(2026, 12, 13), "items": full[:4]}
    assert mod.main() == 0
    report = (tmp_path / "report.md").read_text(encoding="utf-8")
    assert "branch 1: 4 items on 2026-12-13, under half the last list" in report


def sale_snap(day, items, last_sale):
    s = snap("shufersal", "1", day, [(f"72900000{i:05d}", f"מוצר {i}", "5.00") for i in items])
    s.last_sale = last_sale
    return s


def test_branch_that_stopped_selling_is_marked_until_it_sells_again(db_url):
    from sft.prices import load_snapshot

    seed(db_url)
    sold = date(2026, 12, 13)
    with psycopg.connect(db_url) as c:

        def after(day, items, last_sale):
            load_snapshot(c, 1, sale_snap(day, items, last_sale))
            return c.execute("select no_sales_since from store where store_pk = 1").fetchone()[0]

        assert after(date(2026, 12, 20), range(10), sold) is None  # 7 days: not yet
        assert after(date(2026, 12, 21), range(9), sold) == sold
        assert after(date(2026, 12, 22), [], None) == sold  # an empty list changes nothing
        assert after(date(2026, 12, 23), range(9), date(2026, 12, 23)) is None  # open again
        assert after(date(2026, 12, 24), range(9), None) is None  # chain doesn't publish sales


def test_short_list_of_a_branch_that_stopped_selling_is_not_held(db_url):
    from sft.prices import load_snapshot

    seed(db_url)
    sold = date(2026, 12, 13)
    with psycopg.connect(db_url) as c:
        assert not load_snapshot(c, 1, sale_snap(date(2026, 12, 30), range(10), sold)).held
        r = load_snapshot(c, 1, sale_snap(date(2026, 12, 31), range(4), sold))
        assert (r.held, r.removed) == (False, 6)
        r = load_snapshot(c, 1, sale_snap(date(2027, 1, 1), [], None))  # nothing left to list
        assert (r.held, r.removed) == (False, 4)


def test_short_list_with_recent_sales_is_still_held(db_url):
    from sft.prices import load_snapshot

    seed(db_url)
    with psycopg.connect(db_url) as c:
        for day, items, held in ((10, range(10), False), (11, range(4), True)):
            d = date(2026, 12, day)
            assert load_snapshot(c, 1, sale_snap(d, items, d)).held is held
