import os

import psycopg
import pytest

TEST_DB = os.environ.get("TEST_DATABASE_URL")


@pytest.fixture
def db_url(monkeypatch):
    """A clean database for one test. Skipped unless TEST_DATABASE_URL is set (CI sets it)."""
    if not TEST_DB:
        pytest.skip("TEST_DATABASE_URL not set")
    with psycopg.connect(TEST_DB, autocommit=True) as conn:
        conn.execute("drop schema public cascade; create schema public;")
    monkeypatch.setenv("DATABASE_URL", TEST_DB)
    return TEST_DB
