"""Milestone 1: prove the Neon connection works, without printing the secret."""

from __future__ import annotations

from sft.db import connect


def main() -> None:
    with connect() as conn:
        version = conn.execute("select version()").fetchone()[0]
        size = conn.execute("select pg_size_pretty(pg_database_size(current_database()))")
        print(f"Connected to Neon. Server: {version.split(',')[0]}")
        print(f"Database size: {size.fetchone()[0]}")


if __name__ == "__main__":
    main()
