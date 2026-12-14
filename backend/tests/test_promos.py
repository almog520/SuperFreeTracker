"""Promotion rules, with examples taken from real files (docs/generated/explore-promos.md)."""

import json
from decimal import Decimal

from sft.promos import (
    EVERYONE,
    ClubRule,
    build_promo,
    conditions_from_text,
    deal_for_item,
    kaggle_group_rows,
    parse_club,
)


def test_club_simple_forms():
    assert parse_club("0 - כלל הלקוחות") == EVERYONE
    assert parse_club("0") == EVERYONE
    assert parse_club(None) == EVERYONE and parse_club("nan") == EVERYONE
    assert parse_club("1 - המועדון החדש") == ClubRule(((1, "המועדון החדש"),))
    assert parse_club("1 - מועדון עובדים") == ClubRule(((1, "מועדון עובדים"),))
    assert parse_club("2 - מועדון אשראי של הקמעונאי") == ClubRule(
        ((2, "מועדון אשראי של הקמעונאי"),)
    )
    assert parse_club("2") == ClubRule(((2, "מועדון אשראי של הקמעונאי"),))


def test_club_expressions():
    assert parse_club("(1=מועדון שיווק   השקמה|1=מועדון חברתי)") == ClubRule(
        ((1, "מועדון שיווק השקמה"), (1, "מועדון חברתי"))
    )
    assert parse_club("(2=מועדון קרפור אשראי|2=מועדון אפליקציה)") == ClubRule(
        ((2, "מועדון קרפור אשראי"), (2, "מועדון אפליקציה"))
    )
    assert parse_club("2=מועדון קרפור אשראי") == ClubRule(((2, "מועדון קרפור אשראי"),))
    assert parse_club("(0=מועדון קרפור אשראי|0=מועדון אפליקציה)") == EVERYONE
    # Keshet Teamim writes a club with no name: still club-only, not for everyone
    assert parse_club("1=") == ClubRule(((1, "מועדון הקמעונאי"),))
    rule = parse_club(
        "((1=מועדון שיווק   השקמה|1=מועדון לקוחות אשראי))&(3=ישראכרט מגנטי|3=עיגול אגורות)"
    )
    assert rule.clubs == ((1, "מועדון שיווק השקמה"), (1, "מועדון לקוחות אשראי"))
    assert rule.other_condition is True


def test_deal_rules():
    D = Decimal
    # type 3, fixed price
    assert deal_for_item(3, D(1), D("23.90"), D("4.02")) == (D(1), 2390, None)
    # weighed item, price per kg
    assert deal_for_item(3, D("0.01"), D("3.90"), None) == (D("0.01"), 390, None)
    # "2ב24": total for N
    assert deal_for_item(10, D(2), D("24.00"), None) == (D(2), 1200, None)
    # "4ב12.50"
    assert deal_for_item(10, D(4), D("12.50"), None) == (D(4), 313, None)
    # percent off with no deal price
    assert deal_for_item(2, D(1), None, D(30)) == (D(1), None, D(30))
    # percent off: the rate wins over a deal price (Yochananof put 3.90 on a 13.00 item
    # in "30% הנחה", which read as 70% off)
    assert deal_for_item(2, D(1), D("3.90"), D(30)) == (D(1), None, D(30))
    # weighed pack: "סלמי 300 גרם ב15" is 15 for 0.3 kg = 50 per kg (Yochananof 329388)
    assert deal_for_item(10, D("0.30"), D("15.00"), D(9)) == (D("0.30"), 5000, None)
    assert deal_for_item(10, D("0.25"), D("20.00"), None) == (D("0.25"), 8000, None)
    # free gift / nothing usable
    assert deal_for_item(2, D(1), D(0), D(100)) is None
    assert deal_for_item(12, D(1), None, None) is None
    # "spend 59.90, get a gift" filed as 5990 units for 0.10: not a per-item price
    assert deal_for_item(10, D(5990), D("0.10"), None) is None
    # a price that rounds to nothing
    assert deal_for_item(10, D(40), D("0.001"), None) is None


def test_conditions_from_text():
    assert conditions_from_text("מגבונים 6*72 יח רמי לוי ב14.90 מעל 75 מ2") == (7500, None)
    assert conditions_from_text("קטשופ אסם 690-750 גרם ב7.90 מעל 75 מו2") == (7500, Decimal(2))
    assert conditions_from_text("בטטה ב3.9 מוגבל ל3") == (None, Decimal(3))
    assert conditions_from_text("קפה נמס עלית 200 גרם ב23.90 מו2") == (None, Decimal(2))
    assert conditions_from_text("מועדון 2 ב 80") == (None, None)


def row(code="7290000000015", rt=10, mq="2", dp="24", rate=None, gift=None):
    return {
        "item_code": code, "reward_type": rt, "min_qty": mq, "discounted_price": dp,
        "discount_rate": rate, "is_gift_item": gift,
    }  # fmt: skip


def test_build_promo_priced():
    p = build_promo("1", "דגני בוקר 2ב24", None, None, "0", False, [row()])
    assert p.is_priced and p.club == EVERYONE
    assert p.items[0].unit_price_agorot == 1200 and p.items[0].min_qty == 2


def test_coupons_and_gifts_are_not_priced():
    coupon = build_promo("2", "קופון מתנה דלי", None, None, "0", True, [row()])
    assert not coupon.is_priced and coupon.reason_unpriced == "coupon"
    text_coupon = build_promo("3", 'קופון 25 ש"ח הנחה אלטמן', None, None, "0", False, [row()])
    assert not text_coupon.is_priced
    gift = build_promo("4", "סופגניה", None, None, "0", False, [row(dp="0", rate="100")])
    assert not gift.is_priced
    flagged_gift = build_promo("5", "כוסות", None, None, "0", False, [row(gift="1")])
    assert not flagged_gift.is_priced
    no_price = build_promo("6", "SBOX מבצע כרטיס אשראי", None, None, "2", False, [row(dp=None)])
    assert not no_price.is_priced and no_price.reason_unpriced == "no price in file"


def test_min_purchase_amount_field_sets_basket():
    p = build_promo("7", "מבצע", None, None, "0", False, [row()], min_purchase_amount="100")
    assert p.min_basket_agorot == 10000


def test_kaggle_groups_json():
    raw = json.dumps(
        {
            "group": {
                "groupid": "1",
                "minpurchaseamount": "NO_BODY",
                "promotionitems": {
                    "promotionitem": [
                        {"itemcode": "7290004537272", "rewardtype": "3", "minqty": "1",
                         "discountedprice": "11.90", "discountrate": "25.16"},
                        {"itemcode": "280", "rewardtype": "10", "minqty": "2",
                         "discountedprice": "32.00", "discountrate": "NO_BODY"},
                    ]
                },
            }
        }
    )  # fmt: skip
    rows, mpa = kaggle_group_rows(raw)
    assert mpa is None
    assert [(r["item_code"], r["reward_type"]) for r in rows] == [("7290004537272", 3), ("280", 10)]
    p = build_promo("8", "x", None, None, "0", "0", rows)
    assert [i.unit_price_agorot for i in p.items] == [1190, 1600]


def test_kaggle_single_item_is_a_dict_not_a_list():
    raw = '{"group": {"promotionitems": {"promotionitem": {"itemcode": "1", "rewardtype": "3", "minqty": "1", "discountedprice": "2.5"}}}}'  # noqa: E501
    rows, _ = kaggle_group_rows(raw)
    assert len(rows) == 1 and rows[0]["discounted_price"] == "2.5"
    assert kaggle_group_rows("nan") == ([], None)
    assert kaggle_group_rows("{broken") == ([], None)


def test_kaggle_groups_with_text_parts():
    raw = (
        '{"group": [{"minpurchaseamount": "NO_BODY", "promotionitems": "NO_BODY"},'
        ' "NO_BODY", {"promotionitems": {"promotionitem": ["NO_BODY",'
        ' {"itemcode": "7290000000015", "rewardtype": "3", "minqty": "1",'
        ' "discountedprice": "5"}]}}]}'
    )
    rows, mpa = kaggle_group_rows(raw)
    assert [r["item_code"] for r in rows] == ["7290000000015"] and mpa is None
    assert kaggle_group_rows('"NO_BODY"') == ([], None)


def buy(code, mq="1", dp=None):
    return {"item_code": code, "reward_type": 0, "min_qty": mq, "discounted_price": dp}


def get(code, rt=10, mq="1", dp=None, rate=None):
    return {"item_code": code, "reward_type": rt, "min_qty": mq, "discounted_price": dp,
            "discount_rate": rate}  # fmt: skip


def test_second_one_at_half_price_is_25_percent_on_two():
    # Yochananof 377158 "חסה השני ב50% הנחה": buy 1 at 12.90, the second at 6.45 (50%)
    p = build_promo("9", "חסה השני ב50% הנחה", None, None, "0", False,
                    [buy("A", dp="12.90"), get("A", dp="6.45", rate="50")])  # fmt: skip
    assert p.is_priced
    assert [(i.item_code, i.min_qty, i.unit_price_agorot, i.discount_pct) for i in p.items] == [
        ("A", Decimal(2), None, Decimal("25.00"))
    ]


def test_second_one_at_a_price_without_rate():
    # Super-Pharm "השני ב-10 ₪" on a 69.90 item: (69.90 + 10) / 2 = 39.95 each, 42.85% off
    p = build_promo("10", "השני ב-10 ₪", None, None, None, "0",
                    [buy("A", dp="69.90"), get("A", dp="10.00")])  # fmt: skip
    assert p.items[0].min_qty == 2 and p.items[0].discount_pct == Decimal("42.85")


def test_one_plus_one_and_three_plus_one():
    # Victory 268212 "1+1": reward 100% off -> 50% off each of 2 (was: no deal at all)
    p = build_promo("11", "1+1 ניוקי", None, None, None, "0",
                    [buy("A", dp="11.9"), get("A", dp="0", rate="100")])  # fmt: skip
    assert (p.items[0].min_qty, p.items[0].discount_pct) == (2, Decimal("50.00"))
    p = build_promo("12", "יופלה 3+1", None, None, "0", False,
                    [buy("A", mq="3"), get("A", rate="100")])  # fmt: skip
    assert (p.items[0].min_qty, p.items[0].discount_pct) == (4, Decimal("25.00"))


def test_gift_on_another_item_is_not_a_price_cut():
    # Rami Levy 0001427170 "קנה 4 מארזי ארומה - קבל כוסות מתנה": was 21.90 / 4 = 5.48 each
    p = build_promo("13", "קנה 4 מארזי ארומה - קבל כוסות מתנה", None, None, "0", False,
                    [buy("A", mq="4", dp="21.90"),
                     get("CUP", rt=1, mq="4", dp="0", rate="100")])  # fmt: skip
    assert not p.is_priced and p.reason_unpriced == "reward on other items"
    # Keshet Teamim "ציפר 3 שח": the reward needs a voucher item bought with it
    p = build_promo("14", "קורנישון ציפר 3 שח", None, None, "0", False,
                    [buy("VOUCHER", dp="0.01"), get("B", dp="3.01", rate="74.71")])  # fmt: skip
    assert not p.is_priced
