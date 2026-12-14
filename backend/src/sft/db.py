"""Database connection. The connection string only ever comes from the environment."""

from __future__ import annotations

import os

import psycopg
from dotenv import load_dotenv


def database_url() -> str:
    load_dotenv()  # local runs read .env; in GitHub Actions the secret is already in env
    url = os.environ.get("DATABASE_URL", "").strip()
    if not url:
        raise RuntimeError(
            "DATABASE_URL is not set. Add it as a GitHub repository secret "
            "(or to a local .env file that is never committed)."
        )
    return url


def connect() -> psycopg.Connection:
    return psycopg.connect(database_url(), connect_timeout=20)


def alive(conn: psycopg.Connection) -> psycopg.Connection:
    """``conn`` if it still works, else a new connection.

    Jobs hold one connection while they download or geocode for many minutes; Neon closes an
    idle connection (its compute suspends after 5 minutes without queries), and the next
    statement then fails. Call this only between units of work, when nothing is uncommitted."""
    if conn.closed:
        return _reconnect(conn)
    if conn.info.transaction_status != psycopg.pq.TransactionStatus.IDLE:
        return conn  # mid-transaction: the caller still owns that work
    try:
        conn.execute("select 1")
        conn.rollback()
        return conn
    except psycopg.Error:
        return _reconnect(conn)


def _reconnect(conn: psycopg.Connection) -> psycopg.Connection:
    try:
        conn.close()
    except psycopg.Error:
        pass
    print("database connection was closed while idle; reconnecting", flush=True)
    return connect()
