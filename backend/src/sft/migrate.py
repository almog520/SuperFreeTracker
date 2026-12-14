"""Apply backend/sql/*.sql in name order, once each."""

from __future__ import annotations

from pathlib import Path

import psycopg

SQL_DIR = Path(__file__).resolve().parents[2] / "sql"


MIGRATION_LOCK = 742_001  # any fixed number; jobs that start together wait for each other


def migrate(conn: psycopg.Connection) -> list[str]:
    """Apply new migrations. A Postgres advisory lock makes concurrent callers run one at a time."""
    conn.execute("select pg_advisory_lock(%s)", (MIGRATION_LOCK,))
    try:
        applied = _migrate(conn)
        # Commit before unlocking: otherwise the next caller can take the lock, not yet see
        # these migrations, and apply them a second time.
        conn.commit()
        return applied
    except BaseException:
        conn.rollback()
        raise
    finally:
        conn.execute("select pg_advisory_unlock(%s)", (MIGRATION_LOCK,))
        conn.commit()


def _migrate(conn: psycopg.Connection) -> list[str]:
    conn.execute(
        "create table if not exists schema_migration ("
        " name text primary key, applied_at timestamptz not null default now())"
    )
    conn.commit()
    done = {r[0] for r in conn.execute("select name from schema_migration")}
    applied = []
    for path in sorted(SQL_DIR.glob("*.sql")):
        if path.name in done:
            continue
        with conn.transaction():
            conn.execute(path.read_text(encoding="utf-8"))
            conn.execute("insert into schema_migration (name) values (%s)", (path.name,))
        applied.append(path.name)
    return applied


if __name__ == "__main__":
    from sft.db import connect

    with connect() as c:
        print("applied:", migrate(c) or "nothing new")
