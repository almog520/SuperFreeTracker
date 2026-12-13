"""Read one store's full price list from either source, as rows ready for the merge.

Yields Snapshot objects: one store, one price date, its products and prices in agorot.
"""

from __future__ import annotations

import re
from collections.abc import Iterator
from dataclasses import dataclass, field
from datetime import date
from decimal import Decimal, InvalidOperation

from israeli_prices.chains.base import parse_filename
from israeli_prices.gtin import to_gtin14

from sft.chains import Chain
from sft.merge import ProductRow, to_agorot
from sft.sources import fill_file_columns, kaggle_csv, norm_code


@dataclass
class PriceLine:
    product: ProductRow
    price: int
    unit_price: int | None


@dataclass
class Snapshot:
    branch_code: str
    price_date: date
    source_file: str
    lines: list[PriceLine] = field(default_factory=list)


def _text(v) -> str | None:
    if v is None:
        return None
    t = " ".join(str(v).split())
    return None if t in ("", "nan", "None", "לא ידוע", "unknown") else t


def _dec(v) -> Decimal | None:
    t = _text(v)
    if t is None:
        return None
    try:
        d = Decimal(t)
    except InvalidOperation:
        return None
    return d if d.is_finite() else None


def _bool(v) -> bool:
    return str(v).strip().lower() in ("1", "true", "1.0", "yes")


def make_line(
    chain: Chain,
    item_code,
    name,
    price,
    unit_price=None,
    manufacturer=None,
    quantity=None,
    unit_qty=None,
    unit_of_measure=None,
    is_weighted=None,
) -> PriceLine | None:
    """One price row, or None when it cannot be used (no code, no name, no positive price)."""
    code = _text(item_code)
    name_he = _text(name)
    agorot = to_agorot(_dec(price))
    if not code or not name_he or not agorot or agorot <= 0:
        return None
    gtin = to_gtin14(code)
    product = ProductRow(
        item_key=gtin or f"{chain.key}:{code}",
        gtin=gtin,
        chain_key=None if gtin else chain.key,
        name_he=name_he,
        manufacturer=_text(manufacturer),
        quantity=_dec(quantity),
        unit_qty=_text(unit_qty),
        unit_of_measure=_text(unit_of_measure),
        is_weighted=_bool(is_weighted),
    )
    unit = to_agorot(_dec(unit_price))
    return PriceLine(product, agorot, unit if unit and unit > 0 else None)


_DATE_IN_NAME = re.compile(r"(?<!\d)(20\d{2})([01]\d)([0-3]\d)(?:\d{4}|-\d{4,6})?(?!\d)")


def file_date(file_name: str) -> date | None:
    """The publication date in a transparency file name, e.g. ...-20261211-050205.xml."""
    _, _, published = parse_filename(file_name)
    if published:
        return published.date()
    found = _DATE_IN_NAME.findall(file_name)
    if not found:
        return None
    y, m, d = map(int, found[-1])
    try:
        return date(y, m, d)
    except ValueError:
        return None


# --- direct, via israeli-prices --------------------------------------------------------


def snapshots_direct(chain: Chain, branch_codes: set[str]) -> Iterator[Snapshot | Exception]:
    """The newest PriceFull of each wanted branch. Yields an Exception for a branch that fails,
    so one bad branch does not stop the chain."""
    import israeli_prices as ilp
    from israeli_prices import FileType

    adapter = ilp.get_adapter(chain.ip_slug)
    newest = {}
    for ref in adapter.iter_files(file_type=FileType.PRICE_FULL):
        code = norm_code(ref.store_id)
        if code in branch_codes and code not in newest:
            newest[code] = ref
        if len(newest) == len(branch_codes):
            break
    for code in sorted(branch_codes - newest.keys()):
        yield LookupError(f"{chain.key} branch {code}: no PriceFull file listed")
    for code, ref in newest.items():
        try:
            try:
                payload = adapter.download(ref)
            except Exception:  # noqa: BLE001 - signed links can expire: list again, retry once
                ref = adapter.latest(FileType.PRICE_FULL, store_id=code)
                payload = adapter.download(ref)
            pf = ilp.parse(payload)
            d = (ref.published_at.date() if ref.published_at else None) or file_date(ref.name)
            snap = Snapshot(code, d, ref.name)
            for it in pf.items:
                line = make_line(
                    chain, it.item_code, it.name, it.price, it.unit_price, it.manufacturer,
                    it.quantity, it.unit_qty, it.unit_of_measure, it.is_weighted,
                )  # fmt: skip
                if line:
                    snap.lines.append(line)
            yield snap
        except Exception as exc:  # noqa: BLE001
            yield RuntimeError(f"{chain.key} branch {code}: {type(exc).__name__}: {exc}"[:300])


# --- Kaggle CSVs, for geo-blocked chains -------------------------------------------------

KAGGLE_PRICE_COLUMNS = [
    "file_name", "storeid", "itemcode", "itemname", "manufacturename", "unitqty", "quantity",
    "unitofmeasure", "bisweighted", "itemprice", "unitofmeasureprice",
]  # fmt: skip


def snapshots_kaggle(chain: Chain, branch_codes: set[str], api) -> Iterator[Snapshot | Exception]:
    """The newest PriceFull of each wanted branch, from the newest Kaggle version."""
    df = kaggle_csv(api, chain.kaggle_file("price_full"), usecols=KAGGLE_PRICE_COLUMNS)
    df = fill_file_columns(df, extra=("storeid",))
    from_name = df["file_name"].map(lambda n: norm_code(parse_filename(str(n))[1] or ""))
    df["branch"] = df["storeid"].map(norm_code).where(df["storeid"].notna(), from_name)
    df.loc[df["branch"] == "", "branch"] = from_name
    present = set(df["branch"])
    df = df[df["branch"].isin(branch_codes)]
    missing = sorted(branch_codes - set(df["branch"]))
    if missing:
        sample = ", ".join(sorted(present)[:15])
        yield LookupError(
            f"{chain.key}: {len(missing)} branches not in the Kaggle price file"
            f" ({', '.join(missing[:10])}); it has {len(present)} branches, e.g. {sample}"
        )
    for code, part in df.groupby("branch"):
        newest_file = part["file_name"].max()
        part = part[part["file_name"] == newest_file]
        d = file_date(newest_file)
        if d is None:
            yield ValueError(f"{chain.key} branch {code}: no date in {newest_file}")
            continue
        snap = Snapshot(code, d, newest_file)
        for r in part.itertuples(index=False):
            line = make_line(
                chain, r.itemcode, r.itemname, r.itemprice, r.unitofmeasureprice,
                r.manufacturename, r.quantity, r.unitqty, r.unitofmeasure, r.bisweighted,
            )  # fmt: skip
            if line:
                snap.lines.append(line)
        yield snap
