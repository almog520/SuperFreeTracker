"""Fetch raw store lists from each chain's source, as plain dicts.

Direct chains go through ``israeli-prices``. Geo-blocked chains come from the newest version of
the Kaggle dataset (see docs/backfill.md).
"""

from __future__ import annotations

import os
import tempfile
from contextlib import contextmanager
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
    use_kaggle_access_token()
    from kaggle.api.kaggle_api_extended import KaggleApi

    api = KaggleApi()
    api.authenticate()
    return api


def use_kaggle_access_token(env=os.environ) -> None:
    """Kaggle's new API tokens (``KGAT_...``) must be in KAGGLE_API_TOKEN. kaggle 2.2.6
    (Dec 2026) stopped accepting one in KAGGLE_KEY, where the repository secret puts it, so move
    it there. A legacy key (32 hex characters) is left alone."""
    key = (env.get("KAGGLE_KEY") or "").strip()
    if key.upper().startswith("KGAT_"):
        env.setdefault("KAGGLE_API_TOKEN", key)
        env.pop("KAGGLE_KEY")


def kaggle_csv(api, file_name: str, usecols: list[str] | None = None, version: int | None = None):
    """Download one CSV from the dataset (newest version unless ``version``) into a DataFrame
    of strings."""
    import pandas as pd

    with _kaggle_file(api, file_name, version) as path:
        wanted = None
        if usecols:
            header = pd.read_csv(path, nrows=0).columns
            wanted = [c for c in usecols if c in header]
        df = pd.read_csv(path, dtype=str, low_memory=False, usecols=wanted)
        return _add_missing(df, usecols)


def kaggle_csv_filtered(
    api,
    file_name: str,
    usecols: list[str],
    keep,
    extra_file_columns: tuple[str, ...] = (),
    version: int | None = None,
    chunk_rows: int = 500_000,
):
    """Like kaggle_csv for big files: reads in chunks, carries file-level columns down across
    chunk borders, and keeps only rows where ``keep(chunk)`` is true."""
    import pandas as pd

    parts, carry = [], None
    with _kaggle_file(api, file_name, version) as path:
        header = pd.read_csv(path, nrows=0).columns
        wanted = [c for c in usecols if c in header]
        for chunk in pd.read_csv(
            path, dtype=str, low_memory=False, usecols=wanted, chunksize=chunk_rows
        ):
            chunk = _add_missing(chunk, usecols)
            cols = [c for c in (*FILE_LEVEL_COLUMNS, *extra_file_columns) if c in chunk.columns]
            if carry is not None:
                chunk = pd.concat([carry.to_frame().T, chunk], ignore_index=True)
            chunk = fill_file_columns(chunk, extra=extra_file_columns)
            if carry is not None:
                chunk = chunk.iloc[1:]
            carry = chunk.iloc[-1][cols].reindex(chunk.columns) if len(chunk) else carry
            parts.append(chunk[keep(chunk)])
    df = pd.concat(parts, ignore_index=True) if parts else pd.DataFrame(columns=usecols)
    return df


def _add_missing(df, usecols):
    for c in usecols or ():
        if c not in df.columns:
            df[c] = None
    return df


@contextmanager
def _kaggle_file(api, file_name: str, version: int | None):
    spec = KAGGLE_DATASET if version is None else f"{KAGGLE_DATASET}/{version}"
    with tempfile.TemporaryDirectory() as tmp:
        api.dataset_download_file(spec, file_name, path=tmp, force=True, unzip=True)
        yield next(p for p in Path(tmp).rglob("*") if p.is_file())


def kaggle_versions(api) -> list[int]:
    """Dataset version numbers Kaggle still serves, oldest first."""
    from kagglesdk.datasets.types.dataset_api_service import ApiGetDatasetRequest

    owner, slug = KAGGLE_DATASET.split("/")
    with api.build_kaggle_client() as k:
        req = ApiGetDatasetRequest()
        req.owner_slug, req.dataset_slug = owner, slug
        ds = k.datasets.dataset_api_client.get_dataset(req)
    return sorted(v.version_number for v in (ds.versions or []) if v is not None)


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
