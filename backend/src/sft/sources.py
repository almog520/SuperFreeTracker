"""Fetch raw store lists from each chain's source, as plain dicts.

Direct chains go through ``israeli-prices``. Geo-blocked chains come from the newest version of
the Kaggle dataset (see docs/backfill.md).
"""

from __future__ import annotations

import tempfile
from pathlib import Path

from sft.chains import Chain

KAGGLE_DATASET = "erlichsefi/israeli-supermarkets-2024"


def norm_code(value) -> str:
    """'001' -> '1', ' 6600 ' -> '6600'; non-numeric values are kept as stripped text."""
    text = "" if value is None else str(value).strip()
    if text.endswith(".0"):
        text = text[:-2]
    return str(int(text)) if text.isdigit() else text


def _clean(value) -> str | None:
    if value is None:
        return None
    text = str(value).strip()
    return None if text in ("", "nan", "None") else text


def stores_direct(chain: Chain) -> list[dict]:
    import israeli_prices as ilp

    sf = ilp.get_stores(chain.ip_slug)
    return [
        {
            "branch_code": norm_code(s.store_id),
            "sub_chain_id": _clean(s.sub_chain_id),
            "sub_chain_name": _clean(s.sub_chain_name),
            "name": _clean(s.name),
            "address": _clean(s.address),
            "city_raw": _clean(s.city),
            "zip_code": _clean(s.zip_code),
        }
        for s in sf.stores
    ]


def kaggle_api():
    from kaggle.api.kaggle_api_extended import KaggleApi

    api = KaggleApi()
    api.authenticate()
    return api


def kaggle_csv(api, file_name: str, usecols: list[str] | None = None):
    """Download one CSV from the newest dataset version into a DataFrame of strings."""
    import pandas as pd

    with tempfile.TemporaryDirectory() as tmp:
        api.dataset_download_file(KAGGLE_DATASET, file_name, path=tmp, force=True, unzip=True)
        path = next(p for p in Path(tmp).rglob("*") if p.is_file())
        wanted = None
        if usecols:
            header = pd.read_csv(path, nrows=0).columns
            wanted = [c for c in usecols if c in header]
        df = pd.read_csv(path, dtype=str, low_memory=False, usecols=wanted)
        for c in usecols or ():
            if c not in df.columns:
                df[c] = None
        return df


# Columns that describe the whole published file. In the Kaggle CSVs they are filled only on
# the first row of each file and blank on the rest, so they are carried down.
FILE_LEVEL_COLUMNS = (
    "found_folder",
    "file_name",
    "chainid",
    "chainname",
    "subchainid",
    "subchainname",
    "bikoretno",
    "lastupdatedate",
    "lastupdatetime",
)


def fill_file_columns(df, extra: tuple[str, ...] = ()):
    """Carry file-level columns down. ``extra`` adds columns that are file-level for a given
    file kind (e.g. storeid in price and promo files)."""
    cols = [c for c in (*FILE_LEVEL_COLUMNS, *extra) if c in df.columns]
    if "file_name" in cols:
        df = df.copy()
        df[cols] = df[cols].ffill()
    return df


def stores_kaggle(chain: Chain, api) -> list[dict]:
    df = fill_file_columns(kaggle_csv(api, chain.kaggle_file("store")))
    # Several store files can be in one version: keep the newest file's rows.
    if "file_name" in df.columns:
        df = df[df["file_name"] == df["file_name"].max()]
    rows = []
    for r in df.to_dict(orient="records"):
        rows.append(
            {
                "branch_code": norm_code(r.get("storeid")),
                "sub_chain_id": _clean(r.get("subchainid")),
                "sub_chain_name": _clean(r.get("subchainname")),
                "name": _clean(r.get("storename")),
                "address": _clean(r.get("address")),
                "city_raw": _clean(r.get("city")),
                "zip_code": _clean(r.get("zipcode")),
            }
        )
    return rows
