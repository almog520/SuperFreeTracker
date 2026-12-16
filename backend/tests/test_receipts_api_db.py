"""Scanned receipts: read (OCR words -> matched lines and store), save, list, get, delete."""

from datetime import date

import psycopg
import pytest
from fastapi.testclient import TestClient
from test_auth_db import API, ISSUER, OneKey, bearer, token

from sft.api import auth
from sft.api.app import app, get_conn, get_today, get_write_conn
from sft.merge import ProductRow, merge_store_snapshot, upsert_products
from sft.migrate import migrate

TODAY = date(2026, 12, 13)
MILK, BREAD = "7290000000015", "7290000000022"


@pytest.fixture
def db(db_url):
    with psycopg.connect(db_url) as c:
        migrate(c)
        c.execute(
            "insert into chain values ('shufersal', 'Shufersal', 'שופרסל', null, 'direct'),"
            " ('tiv-taam', 'Tiv Taam', 'טיב טעם', null, 'direct')"
        )
        for chain, code, name, lat, lon in [
            ("shufersal", "1", "שופרסל חולון", 32.0110, 34.7802),
            ("tiv-taam", "7", "טיב טעם חולון", 32.0200, 34.7900),
        ]:
            c.execute(
                "insert into store (chain_key, branch_code, name, lat, lon, in_area, is_active,"
                " is_online) values (%s, %s, %s, %s, %s, true, true, false)",
                (chain, code, name, lat, lon),
            )
        ids = upsert_products(
            c,
            [
                ProductRow("0" + MILK, "0" + MILK, None, "חלב 3%"),
                ProductRow("0" + BREAD, "0" + BREAD, None, "לחם אחיד"),
                ProductRow("shufersal:1557", None, "shufersal", "בטטה", is_weighted=True),
                ProductRow("tiv-taam:1557", None, "tiv-taam", "תפוח עץ", is_weighted=True),
            ],
        )
        m, b = ids["0" + MILK], ids["0" + BREAD]
        sweet, apple = ids["shufersal:1557"], ids["tiv-taam:1557"]
        merge_store_snapshot(c, 1, date(2026, 12, 1), {m: (690, None), b: (1000, None),
                                                        sweet: (790, None)})  # fmt: skip
        merge_store_snapshot(c, 2, date(2026, 12, 1), {m: (750, None), b: (900, None),
                                                        apple: (590, None)})  # fmt: skip
        c.commit()
        c.ids = {"milk": m, "bread": b, "sweet": sweet, "apple": apple}
        yield c


@pytest.fixture
def client(db):
    def conn():
        yield db

    app.dependency_overrides[get_conn] = conn
    app.dependency_overrides[get_write_conn] = conn
    app.dependency_overrides[get_today] = lambda: TODAY
    app.dependency_overrides[auth.get_verifier] = lambda: auth.TokenVerifier(
        ISSUER, API, jwk_client=OneKey()
    )
    yield TestClient(app)
    app.dependency_overrides.clear()


def w(x0, y, text, h=20):
    """One word, 10 px per character, as the phone sends it."""
    return [x0, y - h / 2, x0 + 10 * len(text), y + h / 2, text]


# What the phone's reader sends: each text block on its own line, so the amount, the name and
# the code of one printed row arrive as separate lines at the same height.
PHONE_PASS = [
    [w(60, 50, "13/12/2026"), w(180, 50, "19:47")],
    [w(10, 100, "6.90")],
    [w(80, 100, "nan")],
    [w(200, 100, "7290000000016")],  # milk, one digit misread
    [w(10, 130, "10.00")],
    [w(200, 130, "7290000000022")],
    [w(300, 160, "1557")],
    [w(10, 190, "6.01")],
    [w(200, 190, "0.761"), w(260, 190, "X"), w(280, 190, "7.90")],
    [w(10, 240, "22.91"), w(100, 240, "nnwn")],
]


def test_needs_sign_in(client):
    assert client.post("/me/receipts/read", json={"passes": [PHONE_PASS]}).status_code == 401
    assert client.get("/me/receipts").status_code == 401


def test_read_finds_store_products_date_and_total(client, db):
    r = client.post("/me/receipts/read", json={"passes": [PHONE_PASS]}, headers=bearer(token()))
    assert r.status_code == 200, r.text
    got = r.json()
    assert got["store"]["store_id"] == 1  # its shelf prices match the printed amounts
    assert got["stores"][0]["matches"] == 3
    assert got["date"] == "2026-12-13" and got["date_printed"] and got["time"] == "19:47"
    assert got["total"] == 2291 and got["sum"] == 2291
    lines = [(x["product_id"], x["amount"], x["match"]) for x in got["lines"]]
    assert lines == [
        (db.ids["milk"], 690, "price"),  # fixed by check digit + price
        (db.ids["bread"], 1000, "price"),
        (db.ids["sweet"], 601, "price"),  # chain code of the store's chain
    ]
    assert got["lines"][2]["weight_kg"] == 0.761 and got["lines"][2]["unit_price"] == 790
    assert got["lines"][0]["options"][0]["name"] == "חלב 3%"


def test_read_two_photos_of_one_receipt(client, db):
    # the top photo ends with the bread; the bottom one starts with it again (they overlap)
    top = [line for line in PHONE_PASS if line[0][1] < 145]
    bottom = [
        [[x0, y0 + 500, x1, y1 + 500, t] for x0, y0, x1, y1, t in line]
        for line in PHONE_PASS
        if line[0][1] > 115
    ]
    body = {"photos": [[top, top], [bottom]]}
    got = client.post("/me/receipts/read", json=body, headers=bearer(token())).json()
    assert [x["product_id"] for x in got["lines"]] == [
        db.ids["milk"],
        db.ids["bread"],  # once, though both photos have it
        db.ids["sweet"],
    ]
    assert got["total"] == 2291 and got["date"] == "2026-12-13"


def test_read_at_a_store_the_user_picked(client, db):
    body = {"passes": [PHONE_PASS], "store_id": 2}
    got = client.post("/me/receipts/read", json=body, headers=bearer(token())).json()
    assert got["store"]["store_id"] == 2
    # the chain code now means Tiv Taam's product; its price there differs
    assert got["lines"][2]["product_id"] == db.ids["apple"]
    assert got["lines"][2]["match"] == "product"


def test_read_rejects_an_empty_reading(client):
    r = client.post("/me/receipts/read", json={"passes": [[]]}, headers=bearer(token()))
    assert r.status_code == 422
    for body in ({"passes": []}, {"photos": []}, {}, {"photos": [[[]]]}):
        assert (
            client.post("/me/receipts/read", json=body, headers=bearer(token())).status_code == 422
        )


def test_save_list_get_delete_per_user(client, db):
    me, other = bearer(token("user-1")), bearer(token("user-2"))
    body = {
        "store_id": 1,
        "date": "2026-12-13",
        "time": "19:47",
        "total": 2291,
        "lines": [
            {"kind": "item", "product_id": db.ids["milk"], "code": MILK, "amount": 690},
            {"kind": "item", "product_id": db.ids["bread"], "amount": 1000},
            {"kind": "discount", "amount": -100},
            {"kind": "item", "name": "שקית", "code": "9999", "amount": 10},
            {"kind": "item", "product_id": db.ids["sweet"], "weight_kg": 0.761,
             "unit_price": 790, "amount": 601},
        ],
    }  # fmt: skip
    body["reading"] = [[PHONE_PASS]]
    r = client.post("/me/receipts", json=body, headers=me)
    assert r.status_code == 200, r.text
    saved = r.json()
    rid = saved["receipt_id"]
    kept = db.execute("select reading from receipt where receipt_id = %s", (rid,)).fetchone()[0]
    assert kept[0][0][1] == [[10, 90, 50, 110, "6.90"]]  # what the phone read, for re-reading
    assert "reading" not in saved
    assert saved["items"] == 4 and saved["sum"] == 2201 and saved["chain"] == "shufersal"
    assert [x["name"] for x in saved["lines"]] == ["חלב 3%", "לחם אחיד", None, "שקית", "בטטה"]

    mine = client.get("/me/receipts", headers=me).json()
    assert [x["receipt_id"] for x in mine] == [rid]
    assert mine[0]["store_name"] == "שופרסל חולון" and mine[0]["total"] == 2291
    assert client.get("/me/receipts", headers=other).json() == []
    assert client.get(f"/me/receipts/{rid}", headers=other).status_code == 404
    assert client.delete(f"/me/receipts/{rid}", headers=other).status_code == 404

    assert client.get(f"/me/receipts/{rid}", headers=me).json()["lines"][4]["weight_kg"] == 0.761
    assert client.delete(f"/me/receipts/{rid}", headers=me).status_code == 204
    assert client.get("/me/receipts", headers=me).json() == []
    assert db.execute("select count(*) from receipt_line").fetchone()[0] == 0


def test_save_is_validated(client, db):
    me = bearer(token())
    bad = [
        {"date": "2026-12-13", "lines": []},
        {"date": "2026-12-13", "lines": [{"kind": "gift", "amount": 1}]},
        {"date": "2026-12-13", "lines": [{"kind": "item", "code": "12a", "amount": 1}]},
    ]
    for body in bad:
        assert client.post("/me/receipts", json=body, headers=me).status_code == 422
    unknown = {"date": "2026-12-13", "lines": [{"kind": "item", "product_id": 999999, "amount": 1}]}
    assert client.post("/me/receipts", json=unknown, headers=me).status_code == 422
    nostore = {"store_id": 999, "date": "2026-12-13", "lines": [{"kind": "item", "amount": 1}]}
    assert client.post("/me/receipts", json=nostore, headers=me).status_code == 404
