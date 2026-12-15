"""The receipt reader's logic, on hand-made OCR rows (no Tesseract needed)."""

from sft.receipts import (
    Row,
    Word,
    build_lines,
    code_column,
    edit_distance,
    find_total,
    gtin_ok,
    line_up,
    one_digit_fixes,
    resolve,
)


def row(y: float, *words: tuple[float, str]) -> Row:
    """words: (left x, text); each word is 10 px per character wide."""
    return Row(y, 20, [Word(x, x + 10 * len(t), t) for x, t in words])


def test_check_digit():
    assert gtin_ok("7290000104836")
    assert not gtin_ok("7290000104896")  # one digit misread
    assert gtin_ok("8006530029940")
    assert not gtin_ok("729000010483")  # too short for EAN-13, not a valid EAN-12
    assert not gtin_ok("72900001O4836")


def test_one_digit_fixes_contain_the_real_barcode():
    fixes = one_digit_fixes("7290000104896")
    assert "7290000104836" in fixes
    assert all(gtin_ok(f) for f in fixes)
    assert len(fixes) <= 13
    # a 12-digit read that lost a digit
    assert "8006530029940" in one_digit_fixes("800653002994")


def test_edit_distance():
    assert edit_distance("1234", "1234") == 0
    assert edit_distance("1234", "1294") == 1
    assert edit_distance("800653002994", "8006530029940") == 1


def receipt_passes() -> list[list[Row]]:
    """Three OCR passes of the same receipt, each with different mistakes:
    milk 7.35 (barcode), cottage 5.90 x2, a discount of 1.00 under the second cottage,
    then a weighed item "1557" 0.761 kg x 7.90 = 6.01, and the total 24.16."""
    good = [
        row(10, (30, "9546427"), (100, "02-6480684"), (300, "6119264")),  # header phones
        row(100, (10, "7.35"), (80, "WIN"), (200, "7290004131074")),
        row(130, (10, "5.90"), (80, "ANN"), (200, "7290004127329")),
        row(160, (10, "5.90"), (80, "ANN"), (200, "7290004127329")),
        row(190, (10, "1.00"), (80, "nan"), (330, "*")),
        row(220, (80, "Tow"), (300, "1557")),
        row(250, (10, "6.01"), (90, "1"), (200, "0.761"), (260, "X"), (280, "7.90")),
        row(300, (10, "24.16"), (100, "nnwnd")),
    ]
    bad1 = [
        row(101, (10, "7.35"), (200, "7290004131974")),  # one bad digit
        row(131, (10, "5.90"), (200, "729000412")),  # lost half of the barcode
        row(161, (10, "5.99"), (200, "7290004127329")),
        row(191, (10, "1.00")),
        row(221, (300, "1557")),
        row(251, (10, "6.01"), (200, "0.761"), (260, "X"), (280, "7.99")),
        row(301, (10, "24.16")),
    ]
    bad2 = [
        row(99, (10, "7,35"), (200, "7290004131074")),
        row(129, (10, "5.90"), (200, "7290004127325")),  # bad check digit
        row(159, (10, "5.90"), (200, "7290004127329")),
        row(189, (10, "1.00-")),
        row(219, (300, "1557")),
        row(249, (10, "6.01"), (200, "0.761"), (260, "X"), (280, "7.90")),
        row(299, (10, "24.16")),
    ]
    return [good, bad1, bad2]


def test_passes_vote_into_receipt_lines():
    passes = receipt_passes()
    slots = line_up(passes, code_column(passes))
    lines = build_lines(slots)
    got = [(x.kind, x.code, x.amount, x.weight, x.unit_price) for x in lines]
    assert got == [
        ("item", "7290004131074", 7.35, None, None),
        ("item", "7290004127329", 5.90, None, None),
        ("item", "7290004127329", 5.90, None, None),
        ("discount", None, -1.00, None, None),
        ("item", "1557", 6.01, 0.761, 7.90),
    ]
    assert find_total(slots, lines) == 24.16
    assert round(sum(x.amount for x in lines), 2) == 24.16


def test_header_numbers_are_not_barcodes():
    passes = receipt_passes()
    lines = build_lines(line_up(passes, code_column(passes)))
    assert all(x.y > 50 for x in lines)


def test_bad_barcode_resolved_by_database_and_price():
    passes = [
        [row(100, (10, "19.90"), (200, "7290000104896"))],
        [row(100, (10, "19.90"), (200, "7290000104876"))],
        [row(100, (10, "19.90"), (200, "7290000104896"))],
    ]
    (line,) = build_lines(line_up(passes, code_column(passes)))
    assert not line.code_ok
    assert "7290000104836" in line.candidates
    # another candidate is a real product too, but at a different price
    other = next(c for c in line.candidates if c != "7290000104836")
    known = {
        "7290000104836": {"name": "green beans 600g", "price": 19.90},
        other: {"name": "something else", "price": 4.50},
    }
    (out,) = resolve([line], known)
    assert out["code"] == "7290000104836"
    assert out["product"] == "green beans 600g"
    assert out["matched"] == "price agrees"


def test_unknown_code_stays_unmatched():
    passes = [[row(100, (10, "4.85"), (300, "6712"))]] * 2
    (line,) = build_lines(line_up(passes, code_column(passes)))
    (out,) = resolve([line], {})
    assert out["matched"] == "unmatched"
    assert out["code"] == "6712"


def test_quantity_row_gives_the_amount_and_payments_are_not_items():
    """Shufersal style: "barcode name" then "amount  price x qty"; reading stops at the total,
    so payment and savings rows below it are not taken for items."""
    one = [
        row(100, (10, "9.99"), (200, "7290004131074")),
        row(130, (10, "7.35"), (200, "7290000051352")),
        row(160, (10, "5.90"), (200, "7290004127329")),
        row(190, (80, "name"), (200, "7296073091165")),
        row(220, (10, "17.37"), (100, "5.79"), (140, "x"), (160, "3")),
        row(260, (10, "40.61"), (100, "total")),
        row(300, (10, "255.10"), (300, "0130")),  # card payment row with a "code"
    ]
    passes = [one, one]
    slots = line_up(passes, code_column(passes))
    lines = build_lines(slots)
    assert [(x.code, x.amount) for x in lines] == [
        ("7290004131074", 9.99),
        ("7290000051352", 7.35),
        ("7290004127329", 5.90),
        ("7296073091165", 17.37),
    ]
    assert find_total(slots, lines) == 40.61
