"""Every API endpoint, against a real Postgres (TEST_DATABASE_URL) with fixed sample data."""

from datetime import date, datetime
from decimal import Decimal

import psycopg
import pytest
from fastapi.testclient import TestClient

from sft.api.app import app, get_conn, get_today
from sft.chains import BY_KEY
from sft.merge import ProductRow, merge_store_snapshot, upsert_products
from sft.migrate import migrate
from sft.promo_db import save_store_promos
from sft.promos import EVERYONE, ClubRule, DealItem, Promo

TODAY = date(2026, 12, 13)
MILK, BREAD, EGGS, COLA = "7290000000015", "7290000000022", "7290000000039", "7290000000046"
COFFEE = "7290000000053"
CARD = (2, "מועדון אשראי של הקמעונאי")
TIV_CLUB = (1, "המועדון החדש")
HOLON = {"lat": 32.0108, "lon": 34.7800}


@pytest.fixture
def db(db_url):
    with psycopg.connect(db_url) as c:
        migrate(c)
        c.execute(
            "insert into chain values ('shufersal', 'Shufersal', 'שופרסל', null, 'direct'),"
            " ('tiv-taam', 'Tiv Taam', 'טיב טעם', null, 'direct')"
        )
        stores = [  # (chain, code, name, lat, lon): 1 near Holon centre, 2 about 1.5 km, 3 far
            ("shufersal", "1", "שופרסל חולון", 32.0110, 34.7802),
            ("tiv-taam", "7", "טיב טעם חולון", 32.0200, 34.7900),
            ("shufersal", "2", "שופרסל רחוק", 32.2000, 34.9000),
        ]
        for chain, code, name, lat, lon in stores:
            c.execute(
                "insert into store (chain_key, branch_code, name, lat, lon, in_area, is_active,"
                " is_online) values (%s, %s, %s, %s, %s, true, true, false)",
                (chain, code, name, lat, lon),
            )
        ids = upsert_products(
            c,
            [
                ProductRow("0" + MILK, "0" + MILK, None, "חלב 3%", manufacturer="תנובה"),
                ProductRow("0" + BREAD, "0" + BREAD, None, "לחם אחיד"),
                ProductRow("0" + EGGS, "0" + EGGS, None, "ביצים L"),
                ProductRow("0" + COLA, "0" + COLA, None, "קולה 1.5 ליטר"),
                ProductRow("0" + COFFEE, "0" + COFFEE, None, "קפה נמס"),
            ],
        )
        c.commit()
        m, b, e, k = (ids["0" + x] for x in (MILK, BREAD, EGGS, COLA))
        f = ids["0" + COFFEE]
        # Store 1: milk 7.90 since Dec 1, 6.90 from Dec 12 (a price drop); bread; eggs.
        # Coffee: 5.00, raised to 8.00 on Dec 10, then a 7.00 "sale".
        for day, milk, coffee in [(1, 790, 500), (10, 790, 800), (12, 690, 800)]:
            snap = {m: (milk, None), b: (1000, None), e: (1290, None), f: (coffee, None)}
            merge_store_snapshot(c, 1, date(2026, 12, day), snap)
        # Store 2 (Tiv Taam): no eggs; cola.
        merge_store_snapshot(c, 2, date(2026, 12, 12), {m: (750, None), b: (900, None),
                                                         k: (800, None)})  # fmt: skip
        merge_store_snapshot(c, 3, date(2026, 12, 12), {m: (500, None)})
        save_store_promos(c, BY_KEY["shufersal"], 1, TODAY, [
            Promo("P1", "2 ב-18", None, None, EVERYONE, None, None, True, None,
                  [DealItem(BREAD, Decimal(2), unit_price_agorot=900)]),
            Promo("P3", "קפה במבצע", None, None, EVERYONE, None, None, True, None,
                  [DealItem(COFFEE, Decimal(1), unit_price_agorot=700)]),
            Promo("P2", "ביצים באשראי", None, None, ClubRule((CARD,)), None, None, True, None,
                  [DealItem(EGGS, Decimal(1), unit_price_agorot=990)]),
        ])  # fmt: skip
        save_store_promos(c, BY_KEY["tiv-taam"], 2, TODAY, [
            Promo("T1", "קולה למועדון", None, datetime(2099, 1, 1), ClubRule((TIV_CLUB,)), None,
                  None, True, None, [DealItem(COLA, Decimal(1), unit_price_agorot=500)]),
        ])  # fmt: skip
        c.commit()
        c.ids = {"milk": m, "bread": b, "eggs": e, "cola": k, "coffee": f}
        c.clubs = dict(c.execute("select label, club_id from club").fetchall())
        yield c


@pytest.fixture
def client(db):
    def conn():
        yield db

    app.dependency_overrides[get_conn] = conn
    app.dependency_overrides[get_today] = lambda: TODAY
    yield TestClient(app)
    app.dependency_overrides.clear()


def test_health(client):
    assert client.get("/health").json() == {"status": "ok"}


def test_chains_list_clubs(client):
    chains = {c["chain"]: c for c in client.get("/chains").json()}
    assert set(chains) == {"shufersal", "tiv-taam"}
    [card] = chains["shufersal"]["clubs"]
    assert card["kind"] == "credit_card" and card["name_en"] == "Shufersal credit card"
    assert chains["tiv-taam"]["clubs"][0]["name_he"] == "מועדון טיב טעם"


def test_stores_near(client):
    rows = client.get("/stores/near", params=HOLON | {"radius_km": 5}).json()
    assert [r["store_id"] for r in rows] == [1, 2]  # nearest first, far store left out
    assert rows[0]["distance_km"] < 0.1 < rows[1]["distance_km"] < 2
    assert rows[0]["prices_date"] == "2026-12-12"
    assert client.get("/stores/near", params={"lat": 0, "lon": 0}).status_code == 422


def test_branch_that_stopped_selling_is_hidden(client, db):
    db.execute("update store set no_sales_since = '2026-12-01' where store_pk = 1")
    db.commit()
    near = client.get("/stores/near", params=HOLON | {"radius_km": 5}).json()
    assert [r["store_id"] for r in near] == [2]
    prices = client.get(f"/products/barcode/{MILK}", params=HOLON).json()["prices"]
    assert 1 not in [p["store_id"] for p in prices]


def test_stores_near_works_before_the_migration(client, db):
    db.execute("alter table store drop column no_sales_since")
    db.commit()
    near = client.get("/stores/near", params=HOLON | {"radius_km": 5}).json()
    assert [r["store_id"] for r in near] == [1, 2]


def test_search(client, db):
    assert [p["name_he"] for p in client.get("/products/search", params={"q": "חלב"}).json()] == [
        "חלב 3%"
    ]
    by_code = client.get("/products/search", params={"q": MILK}).json()
    assert by_code[0]["barcode"] == MILK and by_code[0]["manufacturer"] == "תנובה"
    assert (
        client.get("/products/search", params={"q": "לחם אחיד"}).json()[0]["product_id"]
        == (db.ids["bread"])
    )
    assert client.get("/products/search", params={"q": "x"}).status_code == 422


def test_product_by_barcode_prices_near(client):
    r = client.get(f"/products/barcode/{MILK}", params=HOLON).json()
    assert r["name_he"] == "חלב 3%"
    assert [(p["store_id"], p["price"]) for p in r["prices"]] == [(1, 690), (2, 750)]
    assert [p["verdict"] for p in r["prices"]] == ["real", "unknown"]
    assert client.get("/products/barcode/7290000000060").status_code == 404
    assert client.get("/products/barcode/abc").status_code == 422


def test_product_prices_with_club(client, db):
    eggs = db.ids["eggs"]
    plain = client.get(f"/products/{eggs}", params=HOLON).json()["prices"][0]
    assert plain["price"] == 1290 and plain["deal_price"] is None
    card = db.clubs[CARD[1]]
    member = client.get(f"/products/{eggs}", params=HOLON | {"clubs": [card]}).json()
    assert member["prices"][0]["price"] == 990
    assert member["prices"][0]["deal_text"] == "ביצים באשראי"
    assert client.get("/products/999999").status_code == 404


def test_history(client, db):
    r = client.get(f"/products/{db.ids['milk']}/history", params={"store_id": 1, "days": 30})
    body = r.json()
    assert [(p["price"], p["valid_from"], p["valid_to"]) for p in body["periods"]] == [
        (790, "2026-12-01", "2026-12-12"),
        (690, "2026-12-12", None),
    ]
    # Dec 1-11 at 7.90 (11 days), Dec 12-13 at 6.90 (2 days)
    assert body["last_30_days"] == {"min": 690, "max": 790, "median": 790, "days_known": 13}
    assert body["current"]["price"] == 690 and body["verdict"] == "real"  # a price drop
    coffee = client.get(f"/products/{db.ids['coffee']}/history", params={"store_id": 1}).json()
    assert coffee["current"]["deal_price"] == 700
    assert coffee["verdict"] == "fake"  # raised from 5.00 to 8.00 before a 7.00 "sale"
    bread = client.get(f"/products/{db.ids['bread']}/history", params={"store_id": 2}).json()
    assert bread["verdict"] == "unknown"  # two days of history
    assert client.get("/products/999999/history", params={"store_id": 1}).status_code == 404


def test_compare_ranks_complete_baskets_first(client, db):
    ids = db.ids
    body = {"items": [{"product_id": ids["milk"]}, {"product_id": ids["bread"], "qty": 3},
                      {"product_id": ids["eggs"]}]} | HOLON  # fmt: skip
    r = client.post("/compare", json=body).json()
    assert r["items"] == 3
    first, second = r["stores"]
    assert first["store_id"] == 1 and first["items_missing"] == []
    # milk 6.90 + bread: 2 at 9.00 and 1 at 10.00 + eggs 12.90
    assert first["total"] == 690 + 2 * 900 + 1000 + 1290
    assert first["saving"] == 200
    assert second["store_id"] == 2 and second["items_missing"] == [ids["eggs"]]
    bad = client.post("/compare", json={"items": []} | HOLON)
    assert bad.status_code == 422


def test_club_savings(client, db):
    ids = db.ids
    body = {"items": [{"product_id": ids["milk"]}, {"product_id": ids["eggs"]}]} | HOLON
    rows = client.post("/clubs/savings", json=body).json()
    assert [(r["chain"], r["saving"]) for r in rows] == [("shufersal", 300)]
    assert rows[0]["total_without"] == 690 + 1290 and rows[0]["total_with"] == 690 + 990
    cola = {"items": [{"product_id": ids["cola"]}]} | HOLON
    assert client.post("/clubs/savings", json=cola).json()[0]["saving"] == 300
    have = cola | {"clubs": [db.clubs[TIV_CLUB[1]]]}
    assert client.post("/clubs/savings", json=have).json() == []


def test_deals(client, db):
    rows = client.get("/deals", params=HOLON).json()
    got = {(d["product"]["name_he"], d["kind"], d["deal_price"]) for d in rows}
    assert got == {("חלב 3%", "price_drop", 690), ("לחם אחיד", "promotion", 900)}  # no coffee
    verdicts = {d["product"]["name_he"]: d["verdict"] for d in rows}
    assert verdicts == {"חלב 3%": "real", "לחם אחיד": "great"}
    assert rows[0]["saving_pct"] >= rows[-1]["saving_pct"]
    card = db.clubs[CARD[1]]
    with_card = client.get("/deals", params=HOLON | {"clubs": [card]}).json()
    assert ("ביצים L", 990) in {(d["product"]["name_he"], d["deal_price"]) for d in with_card}


def test_alerts_price_drop_and_new_deals(client, db):
    ids, card = db.ids, db.clubs[CARD[1]]
    body = HOLON | {
        "since": "2026-12-07",
        "items": [{"product_id": ids["milk"]}, {"product_id": ids["bread"], "qty": 2},
                  {"product_id": ids["eggs"]}, {"product_id": ids["coffee"]},
                  {"product_id": ids["cola"]}],
    }  # fmt: skip
    r = client.post("/alerts", json=body).json()
    assert r["since"] == "2026-12-07"
    got = {a["product"]["name_he"]: a for a in r["alerts"]}
    # Milk: 7.90 on Dec 7, 6.90 today. Bread: 2 for 18 is new and below every past price.
    # Coffee's "sale" is fake, eggs need the card, cola had no price on Dec 7.
    assert set(got) == {"חלב 3%", "לחם אחיד"}
    milk = got["חלב 3%"]
    assert (milk["kind"], milk["price"], milk["was_price"], milk["saving"]) == (
        "price_drop", 690, 790, 100)  # fmt: skip
    assert milk["store"]["store_id"] == 1 and milk["drop_pct"] == 12.7
    bread = got["לחם אחיד"]
    assert (bread["kind"], bread["price"], bread["deal_text"]) == ("deal", 900, "2 ב-18")
    assert [a["product"]["name_he"] for a in r["alerts"]] == ["חלב 3%", "לחם אחיד"]

    with_card = client.post("/alerts", json=body | {"clubs": [card]}).json()["alerts"]
    assert with_card[0]["product"]["name_he"] == "ביצים L" and with_card[0]["price"] == 990

    # One bread alone doesn't get "2 for 18"; a 15% floor leaves out milk's 12.7%.
    body["items"][1]["qty"] = 1
    # (Tiv Taam's bread at 9.00 is not a drop: that branch had no bread price on Dec 7.)
    names = [a["product"]["name_he"] for a in client.post("/alerts", json=body).json()["alerts"]]
    assert names == ["חלב 3%"]
    assert client.post("/alerts", json=body | {"min_drop_pct": 15}).json()["alerts"] == []
    # Since yesterday: milk was already 6.90, nothing new.
    assert client.post("/alerts", json=body | {"since": "2026-12-12"}).json()["alerts"] == []


def test_sector_filter_leaves_out_pharmacies(client, db):
    db.execute(
        "insert into chain (chain_key, name_en, name_he, gs1_chain_id, source, sector)"
        " values ('super-pharm', 'Super-Pharm', 'סופר-פארם', null, 'kaggle', 'pharmacy')"
    )
    pk = db.execute(
        "insert into store (chain_key, branch_code, name, lat, lon, in_area, is_active, is_online)"
        " values ('super-pharm', '5', 'סופר-פארם חולון', 32.0109, 34.7801, true, true, false)"
        " returning store_pk"
    ).fetchone()[0]
    merge_store_snapshot(db, pk, date(2026, 12, 12), {db.ids["milk"]: (600, None)})
    db.commit()

    chains = {c["chain"]: c["sector"] for c in client.get("/chains").json()}
    assert chains == {"shufersal": "supermarket", "tiv-taam": "supermarket",
                      "super-pharm": "pharmacy"}  # fmt: skip
    near = client.get("/stores/near", params=HOLON).json()
    assert pk in [s["store_id"] for s in near]
    assert {s["sector"] for s in near} == {"supermarket", "pharmacy"}
    only_super = client.get("/stores/near", params=HOLON | {"sector": "supermarket"}).json()
    assert [s["store_id"] for s in only_super] == [1, 2]
    assert client.get("/stores/near", params=HOLON | {"sector": "bakery"}).status_code == 422

    milk = {"items": [{"product_id": db.ids["milk"]}]} | HOLON
    assert client.post("/compare", json=milk).json()["stores"][0]["store_id"] == pk  # cheapest
    groceries = client.post("/compare", json=milk | {"sectors": ["supermarket"]}).json()
    assert pk not in [s["store_id"] for s in groceries["stores"]]
    # A scanned product still shows its price at every kind of shop.
    prices = client.get(f"/products/barcode/{MILK}", params=HOLON).json()["prices"]
    assert prices[0]["store_id"] == pk and prices[0]["sector"] == "pharmacy"
