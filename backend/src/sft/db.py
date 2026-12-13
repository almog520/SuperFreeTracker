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
