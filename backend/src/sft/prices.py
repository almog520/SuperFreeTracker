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
from sft.merge import MergeResult, ProductRow, merge_store_snapshot, to_agorot, upsert_products
from sft.sources import kaggle_csv_filtered, norm_code

# A list with under half the items of the branch's current one is more often a bad file than a real
# change, so it is held back while the current prices are at most this many days older than it.
MIN_KEEP_RATIO = 0.5
MAX_HOLD_DAYS = 3
# A branch whose newest sale is more than this many days older than its price list has stopped
# selling (closed, or its tills are disconnected), so its prices are not worth showing.
MAX_DAYS_WITHOUT_SALES = 7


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
    last_sale: date | None = None  # newest sale of any item; None if the chain doesn't say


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


def hold_short_list(conn, store_pk: int, snap: Snapshot) -> bool:
    """Record the snapshot in price_hold instead of merging it, if it is suspiciously short.
    Any list that is not held clears the branch's hold. The caller commits."""
    items = len({line.product.item_key for line in snap.lines})
    current = conn.execute(
        "select price_date, item_count from price_load where store_pk = %s"
        " order by price_date desc limit 1",
        (store_pk,),
    ).fetchone()
    if current is not None:
        day, usual = current
        if snap.price_date < day:
            return False  # the merge refuses it as stale
        short = items < MIN_KEEP_RATIO * usual
        recent = (snap.price_date - day).days <= MAX_HOLD_DAYS
        # A branch that stopped selling really does shrink: don't keep its old prices alive.
        if short and recent and not stopped_selling(conn, store_pk, snap):
            conn.execute(
                """
                insert into price_hold (store_pk, price_date, source_file, item_count)
                values (%s, %s, %s, %s)
                on conflict (store_pk) do update set
                    price_date = excluded.price_date, source_file = excluded.source_file,
                    item_count = excluded.item_count, held_at = now()
                """,
                (store_pk, snap.price_date, snap.source_file, items),
            )
            return True
    conn.execute("delete from price_hold where store_pk = %s", (store_pk,))
    return False


def stopped_selling(conn, store_pk: int, snap: Snapshot) -> bool:
    """Whether the branch has stopped selling, by this list or, if it is empty, by earlier ones."""
    if snap.lines:
        return no_sales_since(snap) is not None
    row = conn.execute(
        "select no_sales_since from store where store_pk = %s", (store_pk,)
    ).fetchone()
    return row is not None and row[0] is not None


def no_sales_since(snap: Snapshot) -> date | None:
    """The branch's last sale, if it has stopped selling; None if it sells or we can't tell."""
    if snap.last_sale and (snap.price_date - snap.last_sale).days > MAX_DAYS_WITHOUT_SALES:
        return snap.last_sale
    return None


def record_sales(conn, store_pk: int, snap: Snapshot) -> None:
    """Set or clear store.no_sales_since. An empty list says nothing new, so it changes nothing:
    it is what a branch that stopped selling ends up with. The caller commits."""
    if snap.lines:
        since = no_sales_since(snap)
        conn.execute(
            "update store set no_sales_since = %s"
            " where store_pk = %s and no_sales_since is distinct from %s",
            (since, store_pk, since),
        )


def load_snapshot(conn, store_pk: int, snap: Snapshot, attempts: int = 3) -> MergeResult:
    """Upsert a snapshot's products, then merge its prices into the branch's history, unless the
    list is so short that the previous prices are kept (``held``).
    Retried on a deadlock with another loader (the work is idempotent)."""
    import time

    from psycopg.errors import DeadlockDetected

    for attempt in range(1, attempts + 1):
        try:
            if hold_short_list(conn, store_pk, snap):
                record_sales(conn, store_pk, snap)
                conn.commit()
                return MergeResult(held=True)
            ids = upsert_products(conn, [line.product for line in snap.lines])
            conn.commit()
            prices = {
                ids[line.product.item_key]: (line.price, line.unit_price) for line in snap.lines
            }
            result = merge_store_snapshot(conn, store_pk, snap.price_date, prices, snap.source_file)
            record_sales(conn, store_pk, snap)
            conn.commit()
            return result
        except DeadlockDetected:
            conn.rollback()
            if attempt == attempts:
                raise
            time.sleep(2 * attempt)
    raise AssertionError("unreachable")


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
            sales = [it.last_sale_time.date() for it in pf.items if it.last_sale_time]
            snap = Snapshot(code, d, ref.name, last_sale=max(sales, default=None))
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


def snapshots_kaggle(
    chain: Chain, branch_codes: set[str], api, version: int | None = None, all_days: bool = False
) -> Iterator[Snapshot | Exception]:
    """The newest PriceFull of each wanted branch from one Kaggle version (default: newest).
    With ``all_days``, one snapshot per branch and day instead (the day's newest file), oldest
    day first: a version holds one to three days."""
    from_name = _branch_from_file_name

    def keep(chunk):
        branch = chunk["storeid"].map(norm_code).where(chunk["storeid"].notna(), "")
        branch = branch.where(branch != "", chunk["file_name"].map(from_name))
        chunk["branch"] = branch
        return branch.isin(branch_codes)

    df = kaggle_csv_filtered(
        api, chain.kaggle_file("price_full"), KAGGLE_PRICE_COLUMNS + ["branch"], keep,
        extra_file_columns=("storeid",), version=version,
    )  # fmt: skip
    missing = sorted(branch_codes - set(df["branch"]))
    if missing:
        yield LookupError(
            f"{chain.key}: {len(missing)} branches not in the Kaggle price file"
            f" ({', '.join(missing[:10])})"
        )
    df["day"] = df["file_name"].map(file_date)
    for name in sorted(set(df.loc[df["day"].isna(), "file_name"]))[:5]:
        yield ValueError(f"{chain.key}: no date in {name}")
    df = df[df["day"].notna()]
    for code, part in df.groupby("branch"):
        if all_days:
            files = part.groupby("day")["file_name"].max().sort_index().items()
        else:
            newest = part["file_name"].max()
            files = [(file_date(newest), newest)]
        for day, file_name in files:
            snap = Snapshot(code, day, file_name)
            for r in part[part["file_name"] == file_name].itertuples(index=False):
                line = make_line(
                    chain, r.itemcode, r.itemname, r.itemprice, r.unitofmeasureprice,
                    r.manufacturename, r.quantity, r.unitqty, r.unitofmeasure, r.bisweighted,
                )  # fmt: skip
                if line:
                    snap.lines.append(line)
            yield snap


def _branch_from_file_name(name) -> str:
    return norm_code(parse_filename(str(name))[1] or "")
