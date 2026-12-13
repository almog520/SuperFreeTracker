from decimal import Decimal

from sft.chains import BY_KEY
from sft.prices import make_line

SHU = BY_KEY["shufersal"]


def test_barcoded_item_is_shared_across_chains():
    line = make_line(SHU, "7290000000015", "חלב 3%", "7.90", "0.79", "תנובה", "1", "ליטר")
    assert line.product.item_key == "07290000000015"
    assert line.product.chain_key is None
    assert line.price == 790 and line.unit_price == 79
    assert line.product.quantity == Decimal("1")


def test_internal_code_is_per_chain():
    line = make_line(SHU, "2000123", "עגבניות", "8.90", is_weighted="1")
    assert line.product.item_key == "shufersal:2000123"
    assert line.product.gtin is None and line.product.chain_key == "shufersal"
    assert line.product.is_weighted is True


def test_unusable_rows_are_skipped():
    assert make_line(SHU, "7290000000015", "חלב", "0") is None
    assert make_line(SHU, "7290000000015", "חלב", "") is None
    assert make_line(SHU, "7290000000015", "", "7.90") is None
    assert make_line(SHU, None, "חלב", "7.90") is None
    assert make_line(SHU, "7290000000015", "חלב", "abc") is None


def test_text_cleanup():
    line = make_line(SHU, " 7290000000015 ", "  חלב   3% ", "7.9", manufacturer="לא ידוע")
    assert line.product.name_he == "חלב 3%"
    assert line.product.manufacturer is None


def test_file_date_formats():
    from datetime import date

    from sft.prices import file_date

    assert file_date("PriceFull7290696200003-001-016-20261211-050205.xml") == date(2026, 12, 11)
    assert file_date("PriceFull7290700100008-000-103-20261210-001612.gz.xml") == date(2026, 12, 10)
    assert file_date("PriceFull7290027600007-001-001-20260824-030000.gz") == date(2026, 8, 24)
    assert file_date("PriceFull7290058140886-001-202612130300.xml") == date(2026, 12, 13)
    assert file_date("no-date-here.xml") is None
