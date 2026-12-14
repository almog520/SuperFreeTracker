"""Sign-in: token checks, saved settings, and the pages Neon Auth sends the browser to."""

import time
from types import SimpleNamespace

import jwt
import psycopg
import pytest
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from fastapi.testclient import TestClient

from sft.api import auth
from sft.api.app import app, get_conn, get_write_conn
from sft.migrate import migrate

ISSUER = "https://auth.example/neondb/auth"
API = "https://api.example"
KEY = Ed25519PrivateKey.generate()


class OneKey:
    """Stands in for Neon Auth's published keys."""

    def get_signing_key_from_jwt(self, token):
        return SimpleNamespace(key=KEY.public_key())


def token(sub="user-1", iss=ISSUER, aud=API, exp_in=3600, key=KEY):
    now = int(time.time())
    claims = {"sub": sub, "iss": iss, "aud": aud, "iat": now, "exp": now + exp_in}
    return jwt.encode(claims, key, algorithm="EdDSA")


@pytest.fixture
def client(db_url):
    with psycopg.connect(db_url) as c:
        migrate(c)

        def conn():
            yield c

        app.dependency_overrides[get_conn] = conn
        app.dependency_overrides[get_write_conn] = conn
        app.dependency_overrides[auth.get_verifier] = lambda: auth.TokenVerifier(
            ISSUER, API, jwk_client=OneKey()
        )
        yield TestClient(app)
        app.dependency_overrides.clear()


def bearer(t):
    return {"Authorization": f"Bearer {t}"}


def test_needs_a_token(client):
    r = client.get("/me/settings")
    assert r.status_code == 401
    assert r.headers["www-authenticate"] == "Bearer"


@pytest.mark.parametrize(
    "bad",
    [
        token(aud="https://other.example"),  # a token for another API
        token(iss="https://evil.example"),  # another issuer (e.g. another branch)
        token(exp_in=-120),  # expired
        token(key=Ed25519PrivateKey.generate()),  # not signed by Neon Auth
        "not-a-jwt",
    ],
)
def test_rejects_bad_tokens(client, bad):
    assert client.get("/me", headers=bearer(bad)).status_code == 401


def test_me(client):
    r = client.get("/me", headers=bearer(token()))
    assert r.status_code == 200
    assert r.json()["user_id"] == "user-1"


def test_settings_round_trip_per_user(client):
    t1, t2 = token("user-1"), token("user-2")
    assert client.get("/me/settings", headers=bearer(t1)).json()["settings"] is None
    body = {
        "language": "he",
        "theme": "dark",
        "radius_km": 7,
        "clubs": [2, 5],
        "items": [{"product_id": 1, "name_he": "חלב", "qty": 2}],
    }
    r = client.put("/me/settings", json=body, headers=bearer(t1))
    assert r.status_code == 200
    got = client.get("/me/settings", headers=bearer(t1)).json()["settings"]
    assert got["clubs"] == [2, 5] and got["items"][0]["qty"] == 2 and got["radius_km"] == 7
    # another user sees nothing of it
    assert client.get("/me/settings", headers=bearer(t2)).json()["settings"] is None
    # saving again replaces
    body["clubs"] = []
    client.put("/me/settings", json=body, headers=bearer(t1))
    assert client.get("/me/settings", headers=bearer(t1)).json()["settings"]["clubs"] == []


def test_settings_are_validated(client):
    r = client.put("/me/settings", json={"radius_km": 99}, headers=bearer(token()))
    assert r.status_code == 422


def test_pages_and_app_links(client):
    for path in ("/auth/login", "/auth/consent", "/auth/callback"):
        r = client.get(path)
        assert r.status_code == 200 and "text/html" in r.headers["content-type"]
        assert auth.ISSUER in r.text
        assert r.headers["cache-control"] == "no-store"
    links = client.get("/.well-known/assetlinks.json").json()
    assert links[0]["target"]["package_name"] == "il.superfreetracker.superfreetracker"


def test_login_page_offers_google_and_email(client):
    html = client.get("/auth/login").text
    for needle in (
        'id="google"',
        'id="email"',
        'id="password"',
        "/sign-in/email",
        "/sign-up/email",
        "/email-otp/send-verification-otp",
        "/email-otp/verify-email",
        "oauth_query: raw",
    ):
        assert needle in html


def test_settings_save_after_reads_on_the_real_pool(db_url):
    """Regression: reads mark the pooled connection read-only; a save on the same
    connection afterwards must still work (it failed on Render with ReadOnlySqlTransaction)."""
    from psycopg_pool import ConnectionPool

    with psycopg.connect(db_url) as c:
        migrate(c)
    pool = ConnectionPool(db_url, min_size=1, max_size=1, open=True)  # one connection, reused
    app.state.pool = pool
    app.dependency_overrides[auth.get_verifier] = lambda: auth.TokenVerifier(
        ISSUER, API, jwk_client=OneKey()
    )
    try:
        client = TestClient(app)  # no "with": keep our pool instead of the app's own
        h = bearer(token(sub="pool-user"))
        assert client.get("/me/settings", headers=h).status_code == 200
        r = client.put("/me/settings", headers=h, json={"language": "he", "items": []})
        assert r.status_code == 200, r.text
        assert client.get("/me/settings", headers=h).json()["settings"]["language"] == "he"
        assert client.get("/chains").status_code == 200  # reads still work afterwards
    finally:
        app.dependency_overrides.clear()
        pool.close()
