"""The receipt reader's logic, on hand-made OCR rows (no Tesseract needed)."""

from sft.receipts import (
    Line,
    Row,
    Word,
    build_lines,
    code_column,
    edit_distance,
    find_total,
    gtin_ok,
    join_photos,
    line_up,
    one_digit_fixes,
    resolve,
    rows_from_lines,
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


def _phone_row(y: float, slant: float, amount: str | None, name: list[str], code: str | None):
    """One printed row as the phone's reader sends it: the amount, the name and the code as
    separate pieces, on a photo tilted by `slant` (dy/dx)."""
    pieces = []

    def word(x0, x1, text):
        mid = y + slant * (x0 + x1) / 2
        return (x0, mid - 8, x1, mid + 8, text)

    if amount:
        pieces.append([word(40, 110, amount)])
    x = 200
    words = []
    for w in name:
        words.append(word(x, x + 60, w))
        x += 75
    pieces.append(words)
    if code:
        pieces.append([word(480, 650, code)])
    return pieces


def _tilted_receipt(slant: float) -> list:
    printed = [
        ("17.90", ["cashew", "salted", "200g", "bag"], "7290018050460"),
        ("12.90", ["melon", "seeds", "200g", "pack"], "7290000377452"),
        ("-5.00", ["discount", "seeds", "2", "for"], None),
        ("6.00", ["cottage", "cheese", "5%", "250g"], "7290002868996"),
        (None, ["avocado", "per", "kg", "loose"], "1014"),
        ("5.12", ["0.575", "X", "8.90", "kg"], None),
        ("-2.30", ["discount", "avocado", "4.9", "kg"], None),
        ("36.92", ["total", "to", "pay", "now"], None),
    ]
    lines = []
    for i, (amount, name, code) in enumerate(printed):
        lines += _phone_row(100 + 30 * i, slant, amount, name, code)
    return lines


def test_a_tilted_photo_keeps_each_amount_with_its_own_row():
    # tilted by 0.06 the code at the right sits 26px lower than the amount at the left: almost
    # a whole row (30px), so without straightening every amount pairs with the row above
    for slant in (0.0, 0.06, -0.06):
        passes = [rows_from_lines(_tilted_receipt(slant))] * 2
        slots = line_up(passes, code_column(passes))
        lines = build_lines(slots)
        got = [(x.kind, x.code, x.amount, x.weight) for x in lines]
        assert got == [
            ("item", "7290018050460", 17.90, None),
            ("item", "7290000377452", 12.90, None),
            ("discount", None, -5.00, None),
            ("item", "7290002868996", 6.00, None),
            ("item", "1014", 5.12, 0.575),
            ("discount", None, -2.30, None),
        ], slant
        assert find_total(slots, lines) == 36.92


def _item(code: str, amount: float) -> Line:
    return Line("item", 0, code, True, {code: 1}, amount, candidates=[code])


def test_two_overlapping_photos_join_into_one_receipt():
    milk, bread, eggs = "7290000000015", "7290000000022", "7290000000039"
    tuna, pasta = "7290017617848", "7290013010018"
    top = [_item(milk, 6.9), _item(bread, 10.0), _item(eggs, 36.34), _item(tuna, 18.9)]
    disc = Line("discount", 0, None, False, {}, -5.0)
    bottom = [_item(eggs, 36.34), _item(tuna, 18.9), disc, _item(pasta, 5.9)]
    got = [(x.code, x.amount) for x in join_photos([top, bottom])]
    assert got == [(milk, 6.9), (bread, 10.0), (eggs, 36.34), (tuna, 18.9), (None, -5.0),
                   (pasta, 5.9)]  # fmt: skip


def test_a_row_cut_by_the_photo_edge_is_not_doubled():
    milk, bread, eggs, tuna = "7290000000015", "7290000000022", "7290000000039", "7290017617848"
    cut = _item("72900", 1.9)  # the bottom row of the first photo, half in the picture
    top = [_item(milk, 6.9), _item(bread, 10.0), _item(eggs, 36.34), cut]
    bottom = [_item(bread, 10.0), _item(eggs, 36.34), _item(tuna, 18.9)]
    got = [x.code for x in join_photos([top, bottom])]
    assert got == [milk, bread, eggs, tuna]


def test_photos_without_overlap_are_put_one_after_the_other():
    a, b = _item("7290000000015", 6.9), _item("7290000000022", 10.0)
    assert [x.code for x in join_photos([[a], [b]])] == [a.code, b.code]


def test_a_word_reaching_into_the_code_column_is_not_glued_to_the_barcode():
    """On a curved receipt the code column drifts: lower rows put their barcodes further left,
    so a name word ending in digits on an upper row reaches past the column's edge."""
    one = [
        row(100, (10, "17.90"), (300, "y11"), (360, "7290018050460")),  # word ends at 330
        row(140, (10, "10.90"), (300, "1J0"), (360, "7290108352481")),
        row(180, (10, "6.00"), (300, "name"), (310, "7290002868996")),
        row(220, (10, "5.90"), (300, "name"), (310, "7290013010018")),
        row(260, (10, "4.90"), (300, "name"), (310, "7290016408980")),
        row(300, (10, "9.50"), (300, "name"), (310, "72901"), (370, "16932033")),  # split code
    ]
    passes = [one]
    lines = build_lines(line_up(passes, code_column(passes)))
    assert [(x.code, x.amount) for x in lines] == [
        ("7290018050460", 17.90),
        ("7290108352481", 10.90),
        ("7290002868996", 6.00),
        ("7290013010018", 5.90),
        ("7290016408980", 4.90),
        ("7290116932033", 9.50),
    ]


def test_a_weight_read_with_two_decimals_still_counts():
    one = [
        row(100, (10, "17.90"), (310, "7290018050460")),
        row(140, (300, "1755")),
        row(180, (10, "7.31"), (200, "1.06"), (250, "X"), (270, "6.90")),
        row(220, (10, "6.00"), (310, "7290002868996")),
    ]
    passes = [one]
    lines = build_lines(line_up(passes, code_column(passes)))
    assert [(x.code, x.amount, x.weight) for x in lines] == [
        ("7290018050460", 17.90, None),
        ("1755", 7.31, 1.06),
        ("7290002868996", 6.00, None),
    ]


def test_an_amount_before_a_quantity_is_not_a_weight():
    one = [
        row(100, (300, "7290002111085")),
        row(140, (10, "8.80"), (200, "4"), (250, "X"), (270, "2.20")),
    ]
    passes = [one]
    lines = build_lines(line_up(passes, code_column(passes)))
    assert [(x.code, x.amount, x.weight) for x in lines] == [("7290002111085", 8.80, None)]


def test_a_missed_total_row_does_not_take_the_amount_before_vat():
    """The summary block: total (not read here), VAT, amount before VAT, VAT rate, and the
    card payment, which repeats the total."""
    one = [
        row(100, (10, "40.00"), (300, "7290018050460")),
        row(130, (10, "50.00"), (300, "7290000377452")),
        row(160, (10, "28.00"), (300, "7290002868996")),
        row(220, (170, "18.00"), (250, "vat")),
        row(250, (170, "100.00"), (250, "before")),
        row(280, (170, "18.00"), (250, "18.00%")),
        row(340, (10, "118.00"), (200, "card")),
    ]
    passes = [one]
    slots = line_up(passes, code_column(passes))
    assert find_total(slots, build_lines(slots)) == 118.00


def test_a_price_not_read_is_filled_from_the_same_item_or_the_shelf_price():
    """Faint print: the first two of three identical items lost their amount."""
    coin = "7290016408980"
    lines = [
        Line("item", 100, coin, True, {coin: 1}, None, candidates=[coin]),
        Line("item", 130, coin, True, {coin: 1}, None, candidates=[coin]),
        Line("item", 160, coin, True, {coin: 1}, 4.90, candidates=[coin]),
        Line("item", 190, "7290000051352", True, {}, None, candidates=["7290000051352"]),
        Line("item", 220, "7290004131074", True, {}, None, candidates=["7290004131074"]),
    ]
    known = {
        coin: {"name": "coins", "price": 5.50},
        "7290000051352": {"name": "milk", "price": 6.90},
        "7290004131074": {"name": "bread", "price": None},
    }
    got = [(d.get("amount"), d.get("estimated", False)) for d in resolve(lines, known)]
    assert got == [(4.90, True), (4.90, True), (4.90, False), (6.90, True), (None, False)]
