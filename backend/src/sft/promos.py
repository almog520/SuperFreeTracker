"""Turn published promotions into priced deals. Rules come from real files (see
docs/generated/explore-promos.md and docs/data-notes.md):

- reward type 3: a fixed price per unit ("ב23.90"); weighed items have min qty 0.01 (per kg)
- reward types 1 and 10: N units for a total ("2ב24": min qty 2, price 24 -> 12 per unit).
  A weighed pack works the same way: "300 גרם ב15" is min qty 0.30 kg for 15 -> 50 per kg.
- reward type 2: percent off. The rate is used, not the deal price: some chains put one
  item's deal price on every item of a "30% off the range" promotion.
- coupons, gifts (100% off), and deals without a price or rate: not priced, shown as text
- a deal price that is not below the regular price is not a deal

Buy-and-get promotions ("1+1", "השני ב-50%", "השני ב-10 ₪", "3+1") come in two groups: the
items to buy (reward type 0, min qty B, price = the regular price) and the reward (min qty R
at a deal price or rate). For an item in both groups the deal is an average over B+R units:
"1+1" is 50% off each of 2, "the second at 50%" is 25% off each of 2. A reward on other items
than the ones bought (a gift cup with 4 coffee sleeves, a product for a "ציפר" voucher) is not a
price cut on what is bought, so it is not priced.

Club labels follow the law's codes: 0 everyone, 1 the chain's club, 2 the chain's credit card,
3 other conditions (vouchers, payment means). Some chains write expressions such as
"((1=מועדון שיווק השקמה|1=מועדון לקוחות אשראי))&(3=תווי זיכוי מימוש|3=עיגול אגורות)".
"""

from __future__ import annotations

import json
import re
from collections.abc import Iterator
from dataclasses import dataclass, field
from datetime import date, datetime
from decimal import Decimal, InvalidOperation

from sft.chains import Chain
from sft.merge import to_agorot

# --- clubs ----------------------------------------------------------------------------


@dataclass(frozen=True)
class ClubRule:
    """clubs: (type, label) pairs, any one of which unlocks the deal. Empty = everyone."""

    clubs: tuple[tuple[int, str], ...] = ()
    other_condition: bool = False


EVERYONE = ClubRule()
_GENERIC = {
    1: "מועדון הקמעונאי",
    2: "מועדון אשראי של הקמעונאי",
}


def _label(text: str) -> str:
    return " ".join(text.split())


def parse_club(raw) -> ClubRule:
    text = "" if raw is None else str(raw).strip()
    if text in ("", "nan", "None", "NO_BODY"):
        return EVERYONE
    # Simple form: "1 - המועדון החדש", "0 - כלל הלקוחות", "2"
    m = re.fullmatch(r"(\d)(?:\s*-\s*(.*))?", text)
    if m:
        code = int(m.group(1))
        if code == 0:
            return EVERYONE
        if code == 3:
            return ClubRule(other_condition=True)
        return ClubRule(((code, _label(m.group(2) or _GENERIC.get(code, str(code)))),))
    # Expression form: AND of OR-groups of "code=name".
    groups = [g for g in re.split(r"\)\s*&\s*\(", text) if g.strip()]
    clubs: list[tuple[int, str]] = []
    other = False
    club_groups = 0
    for g in groups:
        pairs = [
            (c, n.strip() or _GENERIC.get(int(c), c))
            for c, n in re.findall(r"(\d)\s*=\s*([^|()&]*)", g)
        ]
        if not pairs:
            continue
        codes = {int(c) for c, _ in pairs}
        if codes == {0}:
            continue  # "(0=X|0=Y)": everyone
        if codes == {3}:
            other = True
            continue
        club_groups += 1
        clubs += [(int(c), _label(n)) for c, n in pairs if int(c) in (1, 2)]
        if 3 in codes:
            other = True
    if club_groups > 1:
        other = True  # needs two different clubs at once: too specific to price
    return ClubRule(tuple(dict.fromkeys(clubs)), other)


# --- deals ----------------------------------------------------------------------------


@dataclass
class DealItem:
    item_code: str
    min_qty: Decimal
    unit_price_agorot: int | None = None
    discount_pct: Decimal | None = None


@dataclass
class Promo:
    promotion_id: str
    description: str | None
    starts_at: datetime | None
    ends_at: datetime | None
    club: ClubRule
    min_basket_agorot: int | None
    max_qty: Decimal | None
    is_priced: bool
    reason_unpriced: str | None
    items: list[DealItem] = field(default_factory=list)


def dec(v) -> Decimal | None:
    if v is None:
        return None
    t = str(v).strip()
    if t in ("", "nan", "None", "NO_BODY"):
        return None
    try:
        d = Decimal(t)
    except InvalidOperation:
        return None
    return d if d.is_finite() else None


_MIN_BASKET = re.compile(r"מעל\s*(\d+(?:\.\d+)?)")
_MAX_QTY = re.compile(r"(?<![א-ת])(?:מוגבל\s*ל|מו)\s*-?\s*(\d+)(?!\d|\.\d)")


def conditions_from_text(description: str | None) -> tuple[int | None, Decimal | None]:
    """'... ב14.90 מעל 75 מו2' -> (7500 agorot minimum basket, max 2 units)."""
    if not description:
        return None, None
    basket = _MIN_BASKET.search(description)
    limit = _MAX_QTY.search(description)
    return (
        to_agorot(basket.group(1)) if basket else None,
        Decimal(limit.group(1)) if limit else None,
    )


# No real per-item deal asks for more units than this.
MAX_DEAL_QTY = Decimal(50)
# Weighed items' "any amount" min qty: the deal price is per kg.
WEIGHT_STEP = Decimal("0.01")


def deal_for_item(
    reward_type: int | None,
    min_qty: Decimal | None,
    discounted_price: Decimal | None,
    discount_rate: Decimal | None,
) -> tuple[Decimal, int | None, Decimal | None] | None:
    """(min qty, unit price in agorot, percent off) or None when the row carries no price."""
    mq = min_qty if min_qty is not None and min_qty > 0 else Decimal(1)
    if mq > MAX_DEAL_QTY:
        return None  # a spend threshold filed as a quantity ("spend 59.90, get a gift")
    if reward_type == 2 and discount_rate is not None and 0 < discount_rate < 100:
        return mq, None, discount_rate
    if discounted_price is not None and discounted_price > 0:
        # The price is for the whole min qty: "2ב24" (2 units) or "300 גרם ב15" (0.3 kg).
        # 0.01 kg is the "any amount" marker of a price per kg, not a pack size.
        unit = discounted_price if mq <= WEIGHT_STEP or mq == 1 else discounted_price / mq
        agorot = to_agorot(unit)
        return (mq, agorot, None) if agorot and agorot > 0 else None
    if discount_rate is not None and 0 < discount_rate < 100:
        return mq, None, discount_rate
    return None


def build_promo(
    promotion_id,
    description,
    starts_at,
    ends_at,
    club_raw,
    is_coupon,
    rows: list[dict],
    min_purchase_amount=None,
) -> Promo:
    """rows: dicts with item_code, reward_type, min_qty, discounted_price, discount_rate,
    is_gift_item (item level, already falling back to promotion-level values)."""
    desc = " ".join(str(description).split()) if description else None
    basket, max_qty = conditions_from_text(desc)
    mpa = to_agorot(dec(min_purchase_amount))
    if mpa:
        basket = max(basket or 0, mpa)
    promo = Promo(
        promotion_id=str(promotion_id).strip(),
        description=desc,
        starts_at=starts_at,
        ends_at=ends_at,
        club=parse_club(club_raw),
        min_basket_agorot=basket,
        max_qty=max_qty,
        is_priced=False,
        reason_unpriced=None,
    )
    if str(is_coupon).strip().lower() in ("1", "true") or (desc and "קופון" in desc):
        promo.reason_unpriced = "coupon"
        return promo
    buy = [r for r in rows if _reward_type(r) == 0]
    if buy:
        promo.items = buy_and_get_items(buy, [r for r in rows if _reward_type(r) != 0])
        promo.is_priced = bool(promo.items)
        if not promo.is_priced:
            promo.reason_unpriced = "reward on other items"
        return promo
    for r in rows:
        if str(r.get("is_gift_item")).strip().lower() in ("1", "true"):
            continue
        rate = dec(r.get("discount_rate"))
        price = dec(r.get("discounted_price"))
        if rate is not None and rate >= 100 and not price:
            continue  # free gift
        deal = deal_for_item(r.get("reward_type"), dec(r.get("min_qty")), price, rate)
        code = str(r.get("item_code") or "").strip()
        if deal and code:
            mq, unit, pct = deal
            promo.items.append(DealItem(code, mq, unit, pct))
    promo.is_priced = bool(promo.items)
    if not promo.is_priced:
        promo.reason_unpriced = "no price in file"
    return promo


def _reward_type(r: dict) -> int | None:
    v = dec(r.get("reward_type"))
    return int(v) if v is not None else None


def buy_and_get_items(buy: list[dict], rewards: list[dict]) -> list[DealItem]:
    """Deals of a buy-and-get promotion, as percent off each unit of the whole set (B+R)."""
    bought: dict[str, tuple[Decimal, Decimal | None]] = {}
    for r in buy:
        code = str(r.get("item_code") or "").strip()
        mq = dec(r.get("min_qty"))
        if code:
            bought[code] = (mq if mq and mq >= 1 else Decimal(1), dec(r.get("discounted_price")))
    out: dict[str, DealItem] = {}
    for r in rewards:
        code = str(r.get("item_code") or "").strip()
        if code not in bought or code in out:
            continue  # a reward on something else than what is bought: a gift
        b, regular = bought[code]
        rq = dec(r.get("min_qty"))
        rq = rq if rq and rq >= 1 else Decimal(1)
        rate, price = dec(r.get("discount_rate")), dec(r.get("discounted_price"))
        if rate is not None and 0 < rate <= 100:
            off = rate
        elif price is not None and regular and 0 <= price < regular:
            off = (1 - price / regular) * 100
        else:
            continue
        pct = (off * rq / (b + rq)).quantize(Decimal("0.01"))
        if pct > 0 and b + rq <= MAX_DEAL_QTY:
            out[code] = DealItem(code, b + rq, None, pct)
    return list(out.values())


# --- readers --------------------------------------------------------------------------


def promos_from_ilp(pf) -> Iterator[Promo]:
    """From an israeli-prices PromoFile."""
    for p in pf.promotions:
        rows = [
            {
                "item_code": it.item_code,
                "reward_type": it.reward_type if it.reward_type is not None else p.reward_type,
                "min_qty": it.min_qty if it.min_qty is not None else p.min_qty,
                "discounted_price": it.discounted_price
                if it.discounted_price is not None
                else p.discounted_price,
                "discount_rate": it.discount_rate
                if it.discount_rate is not None
                else p.discount_rate,
                "is_gift_item": it.is_gift_item,
            }
            for it in p.items
        ]
        yield build_promo(
            p.promotion_id, p.description, p.start_time, p.end_time, p.club_id, p.is_coupon,
            rows, p.min_purchase_amount,
        )  # fmt: skip


def _as_list(v) -> list:
    if v is None:
        return []
    return v if isinstance(v, list) else [v]


def _dicts(v) -> list[dict]:
    """Objects only: the CSV writes "NO_BODY" or other text where a part is missing."""
    return [x for x in _as_list(v) if isinstance(x, dict)]


def kaggle_group_rows(groups_raw) -> tuple[list[dict], Decimal | None]:
    """Items from the Kaggle CSV 'groups' JSON, plus the largest min purchase amount."""
    if groups_raw is None or str(groups_raw) in ("", "nan", "None"):
        return [], None
    try:
        data = json.loads(groups_raw) if isinstance(groups_raw, str) else groups_raw
    except json.JSONDecodeError:
        return [], None
    rows, min_purchase = [], None
    if not isinstance(data, dict):
        return [], None
    for g in _dicts(data.get("group")):
        mp = dec(g.get("minpurchaseamount"))
        if mp:
            min_purchase = max(min_purchase or mp, mp)
        items = g.get("promotionitems")
        for it in _dicts(items.get("promotionitem") if isinstance(items, dict) else None):
            rt = dec(it.get("rewardtype"))
            rows.append(
                {
                    "item_code": it.get("itemcode"),
                    "reward_type": int(rt) if rt is not None else None,
                    "min_qty": it.get("minqty"),
                    "discounted_price": it.get("discountedprice"),
                    "discount_rate": it.get("discountrate"),
                    "is_gift_item": it.get("isgiftitem"),
                }
            )
    return rows, min_purchase


def parse_time(v) -> datetime | None:
    t = "" if v is None else str(v).strip()
    if t in ("", "nan", "None", "NO_BODY", "''"):
        return None
    for fmt in ("%Y-%m-%dT%H:%M:%S.%f", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%d %H:%M:%S", "%Y-%m-%d"):
        try:
            return datetime.strptime(t, fmt)
        except ValueError:
            continue
    return None


def promos_from_kaggle_rows(records: list[dict]) -> Iterator[Promo]:
    for r in records:
        rows, mpa = kaggle_group_rows(r.get("groups"))
        yield build_promo(
            r.get("promotionid"), r.get("promotiondescription"),
            parse_time(r.get("promotionstartdatetime")), parse_time(r.get("promotionenddatetime")),
            r.get("clubid"), r.get("additionaliscoupon"), rows, mpa,
        )  # fmt: skip


def item_key(chain: Chain, code: str) -> str:
    from israeli_prices.gtin import to_gtin14

    code = code.strip()
    return to_gtin14(code) or f"{chain.key}:{code}"


# --- per-branch files ---------------------------------------------------------------------


@dataclass
class PromoSnapshot:
    branch_code: str
    day: date
    source_file: str
    promos: list[Promo] = field(default_factory=list)


def snapshots_direct(chain: Chain, branch_codes: set[str]) -> Iterator[PromoSnapshot | Exception]:
    """The newest PromoFull of each wanted branch; an Exception for a branch that fails."""
    import israeli_prices as ilp
    from israeli_prices import FileType

    from sft.prices import file_date
    from sft.sources import norm_code

    adapter = ilp.get_adapter(chain.ip_slug)
    newest = {}
    for ref in adapter.iter_files(file_type=FileType.PROMO_FULL):
        code = norm_code(ref.store_id)
        if code in branch_codes and code not in newest:
            newest[code] = ref
        if len(newest) == len(branch_codes):
            break
    for code in sorted(branch_codes - newest.keys()):
        yield LookupError(f"{chain.key} branch {code}: no PromoFull file listed")
    for code, ref in newest.items():
        try:
            try:
                payload = adapter.download(ref)
            except Exception:  # noqa: BLE001 - signed links can expire: list again, retry once
                ref = adapter.latest(FileType.PROMO_FULL, store_id=code)
                payload = adapter.download(ref)
            pf = ilp.parse(payload)
            d = (ref.published_at.date() if ref.published_at else None) or file_date(ref.name)
            yield PromoSnapshot(code, d or date.today(), ref.name, list(promos_from_ilp(pf)))
        except Exception as exc:  # noqa: BLE001
            yield RuntimeError(f"{chain.key} branch {code}: {type(exc).__name__}: {exc}"[:300])


KAGGLE_PROMO_COLUMNS = [
    "file_name", "storeid", "promotionid", "promotiondescription", "promotionstartdatetime",
    "promotionenddatetime", "clubid", "additionaliscoupon", "groups",
]  # fmt: skip


def snapshots_kaggle(
    chain: Chain, branch_codes: set[str], api
) -> Iterator[PromoSnapshot | Exception]:
    """The newest PromoFull of each wanted branch, from the newest Kaggle version.

    Read in chunks, keeping only the wanted branches: some chains' promo CSVs are several GB
    (Super-Pharm's is 3.3 GB) and would not fit in a runner's memory whole."""
    from israeli_prices.chains.base import parse_filename

    from sft.prices import file_date
    from sft.sources import kaggle_csv_filtered, norm_code

    def keep(chunk):
        from_name = chunk["file_name"].map(lambda n: norm_code(parse_filename(str(n))[1] or ""))
        branch = chunk["storeid"].map(norm_code).where(chunk["storeid"].notna(), from_name)
        branch = branch.where(branch != "", from_name)
        chunk["branch"] = branch
        return branch.isin(branch_codes)

    df = kaggle_csv_filtered(
        api, chain.kaggle_file("promo_full"), KAGGLE_PROMO_COLUMNS + ["branch"], keep,
        extra_file_columns=("storeid",),
    )  # fmt: skip
    missing = sorted(branch_codes - set(df["branch"]))
    if missing:
        yield LookupError(
            f"{chain.key}: {len(missing)} branches not in the Kaggle promo file"
            f" ({', '.join(missing[:10])})"
        )
    for code, part in df.groupby("branch"):
        newest_file = part["file_name"].max()
        part = part[part["file_name"] == newest_file]
        d = file_date(newest_file)
        if d is None:
            yield ValueError(f"{chain.key} branch {code}: no date in {newest_file}")
            continue
        records = part.astype(object).where(part.notna(), None).to_dict(orient="records")
        yield PromoSnapshot(code, d, newest_file, list(promos_from_kaggle_rows(records)))
