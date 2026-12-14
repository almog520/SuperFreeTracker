"""sft.db.alive against a real Postgres: a connection the server closed is replaced."""

import psycopg

from sft.db import alive, connect


def test_alive_keeps_a_working_connection(db_url):
    with connect() as conn:
        assert alive(conn) is conn


def test_alive_replaces_a_connection_the_server_closed(db_url):
    conn = connect()
    pid = conn.info.backend_pid
    with psycopg.connect(db_url, autocommit=True) as admin:
        admin.execute("select pg_terminate_backend(%s)", (pid,))
    new = alive(conn)
    try:
        assert new is not conn and conn.closed
        assert new.execute("select 1").fetchone() == (1,)
    finally:
        new.close()


def test_alive_leaves_an_open_transaction_alone(db_url):
    with connect() as conn:
        conn.execute("select 1")  # a transaction is now open
        assert alive(conn) is conn
