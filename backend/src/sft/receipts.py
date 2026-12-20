"""Reading supermarket receipts with Tesseract (free, runs on our own machine).

One Tesseract pass misreads many digits on a phone photo of a receipt, but different image
clean-ups misread different digits. So the image is read several times, the passes are lined up
row by row, and each row's fields are decided by vote. Barcodes are checked with their GS1 check
digit, which rejects almost every misread; a barcode that still fails gets candidate fixes
(every one-digit change that passes the check digit), and the database decides which candidate
is a real product with the printed price.

Only the numbers matter here: barcodes, internal codes, amounts, weights. Product names come
from our database, never from the receipt, so the Hebrew text is not read.

Layout assumed (Israeli receipts, right to left): the amount is in the left column, the code in
the right column. A weighed item takes two rows: "name  code", then "amount  weight X price".
"""

from __future__ import annotations

import re
import statistics
from collections import Counter
from dataclasses import dataclass, field

# --- barcodes -----------------------------------------------------------------------------


def gtin_ok(code: str) -> bool:
    """GS1 check digit (EAN-8/12/13/14)."""
    if not code.isdigit() or len(code) not in (8, 12, 13, 14):
        return False
    digits = [int(c) for c in code]
    body = reversed(digits[:-1])
    total = sum(d * (3 if i % 2 == 0 else 1) for i, d in enumerate(body))
    return (10 - total % 10) % 10 == digits[-1]


def one_digit_fixes(code: str) -> list[str]:
    """Check-digit-valid codes one digit away from `code`: one digit changed (at most one
    per position), or, for a 12-digit read of a 13-digit barcode, one digit added."""
    out = []
    for i in range(len(code)):
        for d in "0123456789":
            if d != code[i]:
                c = code[:i] + d + code[i + 1 :]
                if gtin_ok(c):
                    out.append(c)
    if len(code) == 12:
        for i in range(13):
            for d in "0123456789":
                c = code[:i] + d + code[i:]
                if gtin_ok(c) and c not in out:
                    out.append(c)
    return out


def edit_distance(a: str, b: str) -> int:
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]


# --- one OCR row --------------------------------------------------------------------------


@dataclass
class Word:
    x0: float
    x1: float
    text: str

    @property
    def x(self) -> float:
        return (self.x0 + self.x1) / 2


@dataclass
class Row:
    """One text line from one OCR pass, in original-image pixels."""

    y: float
    height: float
    words: list[Word]

    @property
    def text(self) -> str:
        return " ".join(w.text for w in sorted(self.words, key=lambda w: w.x0))


AMOUNT = re.compile(r"^[*\-~“\"'‘(]?(\d{1,4})[.,](\d{2})(-?)$")
# "0.575 X 8.90"; OCR may drop the weight's last digit ("1.06 X 6.90") but then only a bare
# "X" may follow, so "8.80 4 X 2.20" (amount, then quantity) is not taken for a weight
WEIGHT = re.compile(
    r"(\d)[.,](\d{3}(?=\s*\S{0,3}?\s*[xX×¥*])|\d{2}(?=\s*[xX×¥*]))\s*\S{0,3}?\s*[xX×¥*]"
    r"\s*(\d{1,3})[.,](\d{2})"
)
# Characters Tesseract puts inside a digit run where the photo had a gap or a blot.
_GAP = re.compile(r"(?<=\d)[ ;:i!|l'](?=\d)")


@dataclass
class Fields:
    barcode: str | None = None  # 12-14 digits as read (check digit not yet verified)
    short_code: str | None = None  # chain-internal code (produce, own brands), 3-7 digits
    amount: float | None = None  # left column
    weight: float | None = None  # kg, from "weight X price"
    unit_price: float | None = None
    negative: bool = False  # discount: "-10.00", "10.00-" or a "*" line
    largest: float | None = None  # largest amount anywhere on the row (for the total)


def read_fields(row: Row, code_x: float, left: float = 0.0) -> Fields:
    """Fields of one row. code_x: left edge of the barcode column; left: the receipt's left
    edge. Amounts sit in the left half between the two, codes right of code_x."""
    f = Fields()
    text = row.text
    # barcodes only in the code column (the header has phone and company numbers)
    # A barcode is one printed word: match word by word first, so a neighbouring word that
    # reaches into the column (the column drifts on a curved receipt) can't glue digits onto
    # it. Only when OCR split the barcode itself, join the column's words.
    column = [w for w in sorted(row.words, key=lambda w: w.x0) if w.x1 > code_x]
    for piece in [*(w.text for w in reversed(column)), " ".join(w.text for w in column)]:
        if m := re.search(r"(?<!\d)(\d{12,14})(?!\d)", _GAP.sub("", piece)):
            f.barcode = m.group(1)
            break
    if m := WEIGHT.search(text.replace(" .", ".")):
        f.weight = float(f"{m.group(1)}.{m.group(2)}")
        f.unit_price = float(f"{m.group(3)}.{m.group(4)}")
    words = sorted(row.words, key=lambda w: w.x)
    found = [AMOUNT.match(w.text) for w in words]
    found = [float(f"{m.group(1)}.{m.group(2)}") for m in found if m]
    f.largest = max(found, default=None)
    for w in words:  # leftmost amount-looking word in the amount column
        m = AMOUNT.match(w.text)
        if m and w.x < left + (code_x - left) * 0.5:
            f.amount = float(f"{m.group(1)}.{m.group(2)}")
            f.negative = w.text.startswith("-") or m.group(3) == "-"
            break
    if not f.barcode and f.weight is None:
        right = [w for w in words if w.x > code_x - 20]
        if right and re.fullmatch(r"\d{3,7}", right[-1].text):
            f.short_code = right[-1].text
    if text.rstrip().endswith("*") or text.lstrip().startswith("*"):
        f.negative = f.negative or (f.amount is not None and not f.barcode)
    return f


def _piece_slant(words: list[tuple[float, float, float, float, str]], h: float) -> float | None:
    """The slant (dy/dx) of one printed piece, from its words' middles (least squares), or
    None when its words are too close together to tell."""
    pts = [((w[0] + w[2]) / 2, (w[1] + w[3]) / 2) for w in words]
    xs = [x for x, _ in pts]
    if len(pts) < 2 or max(xs) - min(xs) < 3 * h:
        return None
    mx = sum(xs) / len(xs)
    my = sum(y for _, y in pts) / len(pts)
    sxx = sum((x - mx) ** 2 for x in xs)
    k = sum((x - mx) * (y - my) for x, y in pts) / sxx
    return k if abs(k) <= 0.25 else None


def _slants(pieces: list[tuple[float, float | None]], h: float) -> list[float]:
    """Each piece's slant: the median of the measured slants of pieces within a few rows of
    it, since a photo of a long receipt is often bent or shot at an angle (the slant changes
    down the receipt). Pieces: (middle height, own slant or None)."""
    known = sorted((y, k) for y, k in pieces if k is not None)
    if not known:
        return [0.0] * len(pieces)
    out = []
    for y, _ in pieces:
        near = [k for yk, k in known if abs(yk - y) <= 8 * h]
        if len(near) < 3:  # too few nearby: the closest few
            near = [k for _, k in sorted(known, key=lambda t: abs(t[0] - y))[:5]]
        out.append(statistics.median(near))
    return out


def rows_from_lines(lines: list[list[tuple[float, float, float, float, str]]]) -> list[Row]:
    """One pass of a reader that splits a printed row into several lines (the phone's text
    reader puts the amount, the name and the code in separate blocks): joins lines whose
    middles are at the same height into one Row. Each line: words as (x0, y0, x1, y1, text)."""
    raw = []
    for words in lines:
        words = [w for w in words if str(w[4]).strip()]
        if not words:
            continue
        mid = statistics.median((w[1] + w[3]) / 2 for w in words)
        height = statistics.median(w[3] - w[1] for w in words)
        x = (min(w[0] for w in words) + max(w[2] for w in words)) / 2
        ws = [Word(w[0], w[2], str(w[4]).strip()) for w in words]
        raw.append((x, mid, height, ws, _piece_slant(words, height)))
    if not raw:
        return []
    # A tilted photo puts the amount (left) and the code (right) of one row at different
    # heights: straighten each piece by the slant measured around it.
    h_all = statistics.median(r[2] for r in raw)
    slopes = _slants([(r[1], r[4]) for r in raw], h_all)
    x_mid = statistics.median(r[0] for r in raw)
    parts = [(y - k * (x - x_mid), h, ws) for (x, y, h, ws, _), k in zip(raw, slopes, strict=True)]
    tol = 0.6 * statistics.median(h for _, h, _ in parts)  # rows are straightened above
    parts.sort(key=lambda p: p[0])
    rows: list[Row] = []
    for mid, height, words in parts:
        last = rows[-1] if rows else None
        if last and abs(last.y - mid) <= tol:
            n = len(last.words)
            last.words.extend(words)
            last.y = (last.y * n + mid * len(words)) / len(last.words)
        else:
            rows.append(Row(mid, height, list(words)))
    return rows


_DATE = re.compile(r"(?<!\d)(\d{1,2})[/.](\d{1,2})[/.](\d{4}|\d{2})(?!\d)")
_TIME = re.compile(r"(?<!\d)([01]?\d|2[0-3]):([0-5]\d)(?!\d)")


def find_date(passes: list[list[Row]]) -> tuple[str | None, str | None]:
    """The purchase date (YYYY-MM-DD) and time (HH:MM) printed on the receipt, by vote."""
    import datetime as dt

    dates, times = Counter(), Counter()
    for rows in passes:
        for r in rows:
            for m in _DATE.finditer(r.text):
                d, mo, y = int(m.group(1)), int(m.group(2)), int(m.group(3))
                y = y + 2000 if y < 100 else y
                try:
                    dates[dt.date(y, mo, d).isoformat()] += 1
                except ValueError:
                    pass
            for m in _TIME.finditer(r.text):
                times[f"{int(m.group(1)):02d}:{m.group(2)}"] += 1
    date = dates.most_common(1)[0][0] if dates else None
    time = times.most_common(1)[0][0] if times else None
    return date, time


# --- lining up passes ---------------------------------------------------------------------


@dataclass
class Slot:
    """One printed row, seen by several passes."""

    y: float
    seen: list[Fields] = field(default_factory=list)

    def vote(self, attr: str):
        values = [getattr(f, attr) for f in self.seen if getattr(f, attr) is not None]
        return Counter(values).most_common(1)[0][0] if values else None

    def weighed(self, *hints: float | None) -> tuple[float, float, float | None] | None:
        """(weight, unit price, amount): the most common reading where weight x price equals
        the amount (read on this row, or a hint from the row above), else the most common
        weight and price."""
        pairs = Counter((f.weight, f.unit_price) for f in self.seen if f.weight is not None)
        if not pairs:
            return None
        amounts = Counter(f.amount for f in self.seen if f.amount is not None)
        amounts.update(h for h in hints if h is not None)
        for (w, u), _ in pairs.most_common():
            for a, _ in amounts.most_common():
                if abs(round(w * u + 1e-9, 2) - a) <= 0.011:
                    return w, u, a
        w, u = pairs.most_common(1)[0][0]
        return w, u, None

    def barcode_reads(self) -> Counter:
        return Counter(f.barcode for f in self.seen if f.barcode)


def code_column(passes: list[list[Row]]) -> float:
    lefts = []
    for rows in passes:
        for r in rows:
            for w in r.words:
                if re.fullmatch(r"\d{12,14}", _GAP.sub("", w.text)):
                    lefts.append(w.x0)
    return (
        statistics.median(lefts)
        if lefts
        else 0.6 * max((w.x1 for rows in passes for r in rows for w in r.words), default=1000)
    )


def line_up(passes: list[list[Row]], code_x: float) -> list[Slot]:
    """Group rows of all passes that sit at the same height into slots."""
    # the receipt's left edge (the photo may have background on the left)
    lefts = sorted(w.x0 for rows in passes for r in rows for w in r.words)
    left = lefts[len(lefts) // 50] if lefts else 0.0
    heights = [r.height for rows in passes for r in rows if r.height > 0]
    tol = 0.45 * (statistics.median(heights) if heights else 30)
    slots: list[Slot] = []
    for rows in passes:
        for r in rows:
            f = read_fields(r, code_x, left)
            if not any((f.barcode, f.short_code, f.amount, f.weight, f.largest)):
                continue
            near = min(slots, key=lambda s: abs(s.y - r.y), default=None)
            if near and abs(near.y - r.y) <= tol:
                near.seen.append(f)
                near.y += (r.y - near.y) / len(near.seen)
            else:
                slots.append(Slot(r.y, [f]))
    slots.sort(key=lambda s: s.y)
    # a row seen by too few passes is noise; with one or two passes (the phone) keep all
    quorum = 1 if len(passes) <= 2 else max(2, len(passes) // 4)
    return [s for s in slots if len(s.seen) >= quorum]


# --- receipt lines ------------------------------------------------------------------------


@dataclass
class Line:
    kind: str  # item | discount
    y: float
    code: str | None  # best read: check-digit-valid barcode, short code, or raw read
    code_ok: bool  # a pass read this barcode with a valid check digit (or read a short code)
    reads: dict[str, int]  # every barcode read with its votes
    amount: float | None
    weight: float | None = None
    unit_price: float | None = None
    candidates: list[str] = field(default_factory=list)  # codes the database should look up

    def as_dict(self) -> dict:
        return {k: v for k, v in self.__dict__.items() if v not in (None, [], {})}


def find_total(slots: list[Slot], lines: list[Line]) -> float | None:
    """The amount to pay: the first amount below the last line that is near the sum of the
    lines (rows further down hold payments, VAT and club savings)."""
    if not lines:
        return None
    summed = sum(line.amount or 0 for line in lines)
    below = [s.vote("largest") for s in slots if s.y > lines[-1].y + 5]
    found = [v for v in below if v is not None and v >= summed * 0.5]
    if not found:
        return None
    # OCR can miss the total row; the amount before VAT is the next one down. So prefer the
    # amount that equals the sum of the lines, then one printed twice (total and payment)
    for v in found:
        if abs(v - summed) < 0.005:
            return v
    for v in found:
        if found.count(v) > 1:
            return v
    return found[0]


def is_total(s: Slot, lines: list[Line]) -> bool:
    """Is this the subtotal or total row, which ends the purchases? Its amount is at least
    most of the sum read so far (no upper bound: when rows were missed, the printed total is
    above that sum) and well above any single item. It has no code, though OCR sometimes
    sees one in its Hebrew words, so a code is allowed when the amount is far above every
    item."""
    # prefer the amount column: other numbers on the row (like "++7.90" in a discount's
    # description) can misread as a large amount
    big = s.vote("amount") or s.vote("largest")
    paid = [x.amount for x in lines if x.kind == "item" and x.amount]
    if big is None or len(paid) < 3 or big < 0.7 * sum(x.amount or 0 for x in lines):
        return False
    coded = any(f.barcode or f.short_code for f in s.seen)
    top = max(paid)
    return (not coded and big > 2 * top) or (len(paid) >= 5 and big > 3 * top)


def build_lines(slots: list[Slot]) -> list[Line]:
    lines: list[Line] = []
    pool = Counter()  # every check-valid barcode any pass read, anywhere on the receipt
    for s in slots:
        for code, n in s.barcode_reads().items():
            if gtin_ok(code):
                pool[code] += n

    n_passes = max((len(s.seen) for s in slots), default=0)

    def is_short(line: Line | None) -> bool:
        return bool(line and line.kind == "item" and line.code and len(line.code) < 8)

    for s in slots:
        if is_total(s, lines):
            break
        reads = s.barcode_reads()
        n_barcode = sum(reads.values())
        n_short = sum(1 for f in s.seen if f.short_code)
        amount = s.vote("amount")
        weighed = s.weighed()
        prev = lines[-1] if lines else None
        if prev and prev.kind == "item" and prev.code and len(prev.code) >= 8:
            # a tilted photo lets the barcode above leak into the row under it: a row whose
            # only code is (the tail of) the previous barcode, with a smaller amount, is that
            # item's discount
            spill = {c for c in reads if edit_distance(c, prev.code) <= 2}
            spill |= {
                f.short_code
                for f in s.seen
                if f.short_code
                and edit_distance(f.short_code, prev.code[-len(f.short_code) :]) <= 1
            }
            leaked = spill and n_barcode + n_short == sum(
                1 for f in s.seen if f.barcode in spill or f.short_code in spill
            )
            minority = (n_barcode + n_short) * 2 < len(s.seen)
            if leaked and minority and amount is not None and prev.amount and amount < prev.amount:
                lines.append(Line("discount", s.y, None, False, {}, -abs(amount)))
                continue
        if n_barcode >= 2 or (n_barcode and n_barcode >= n_short):
            # candidates for the database, best guess first: valid reads, valid reads of a
            # similar barcode elsewhere on the receipt (duplicate items), one-digit fixes
            valid = sorted((c for c in reads if gtin_ok(c)), key=lambda c: -reads[c])
            top = [c for c, _ in reads.most_common(3)]
            near = sorted(
                (c for c in pool if min(edit_distance(c, t) for t in top) <= 3),
                key=lambda c: -pool[c],
            )
            fixes = [f for t in top for f in one_digit_fixes(t)]
            cands = list(dict.fromkeys(valid + near + fixes))
            code = cands[0] if cands else top[0]
            lines.append(
                Line("item", s.y, code, bool(valid), dict(reads), amount, candidates=cands)
            )
        elif n_short and weighed is None:
            code = s.vote("short_code")
            if (
                is_short(prev)
                and prev.weight is None
                and (prev.code.endswith(code) or code.endswith(prev.code))
            ):
                # the same code row, split in two by passes that joined it to the amount
                prev.amount = prev.amount or amount
                if len(code) > len(prev.code):
                    prev.code = prev.candidates[0] = code
                continue
            lines.append(Line("item", s.y, code, True, {}, amount, candidates=[code]))
        elif weighed is not None:
            # the weight row; passes that ran it together with the code row also saw the code
            if is_short(prev) and prev.weight is None:
                w, u, a = s.weighed(prev.amount, amount)
                prev.weight, prev.unit_price = w, u
                # no reading of the amount agrees with weight x price: the printed amount is
                # weight x price, so a misread amount loses to two readings that agree
                prev.amount = a or round(w * u + 1e-9, 2)
            elif n_short:
                w, u, a = weighed
                code = s.vote("short_code")
                a = a or round(w * u + 1e-9, 2)
                lines.append(Line("item", s.y, code, True, {}, a, w, u, [code]))
        elif amount is not None and prev and prev.kind == "item" and prev.amount is None:
            prev.amount = amount  # "price x qty" row under the item: the amount is here
        elif amount is not None and prev and prev.kind == "item":
            # a row with only an amount, right under an item: that item's discount
            # (Tesseract often drops the minus sign, so it is not required)
            # A weighed item's own rows also carry amounts, so after one only a row marked
            # as a discount ("-2.30", "2.30-", "*") counts.
            marked = any(f.negative for f in s.seen)
            echo = (
                not marked
                and prev.amount
                and len(s.seen) * 2 <= n_passes
                and edit_distance(f"{amount:.2f}", f"{prev.amount:.2f}") <= 1
            )
            if echo:  # the item's own amount, read a little lower by one pass
                continue
            if (prev.weight is None or marked) and prev.amount and amount <= prev.amount:
                lines.append(Line("discount", s.y, None, False, {}, -abs(amount)))
    for line in lines:  # weight x price is printed: fill a missing amount
        if line.amount is None and line.weight is not None and line.unit_price is not None:
            line.amount = round(line.weight * line.unit_price + 1e-9, 2)
    # the header (phone, company and till numbers) can look like codes: purchases start at
    # the first line with an amount
    while lines and lines[0].amount is None:
        lines.pop(0)
    return lines


def _same_line(a: Line, b: Line) -> bool:
    """The same printed line, seen on two photos."""
    if a.kind != b.kind or a.amount != b.amount:
        return False
    if a.kind == "discount":
        return True
    return bool(set(a.candidates) & set(b.candidates)) or a.code == b.code


def _overlap(top: list[Line], bottom: list[Line]) -> int:
    """How many lines that end `top` also start `bottom` (0 if none, or too unsure)."""
    for n in range(min(len(top), len(bottom)), 0, -1):
        tail, head = top[-n:], bottom[:n]
        if all(_same_line(a, b) for a, b in zip(tail, head, strict=True)):
            # one shared line could be chance (two equal items in a row); trust it only if
            # it is a whole barcode line
            if n >= 2 or (head[0].kind == "item" and len(head[0].code or "") >= 8):
                return n
            return 0
    return 0


def join_photos(parts: list[list[Line]]) -> list[Line]:
    """One receipt from several photos, top to bottom. Photos of a long receipt overlap a
    little: the lines that end one photo and start the next are kept once. A photo's edge can
    cut a row in half, so the last line above and the first line below may be left out of
    the overlap. Without an overlap the photos are put one after the other."""
    out: list[Line] = []
    for lines in parts:
        best = (0, 0, 0)  # (shared lines, lines cut at the bottom of `out`, at the top of `lines`)
        for cut_top in (0, 1):
            for cut_bottom in (0, 1):
                upper = out[: len(out) - cut_top] if cut_top else out
                n = _overlap(upper, lines[cut_bottom:])
                if n > best[0]:
                    best = (n, cut_top, cut_bottom)
        n, cut_top, cut_bottom = best
        if n:
            out = out[: len(out) - cut_top] if cut_top else out
            out += lines[cut_bottom + n :]
        else:
            out += lines
    return out


# --- choosing among candidates with the database ------------------------------------------


def resolve(lines: list[Line], known: dict[str, dict]) -> list[dict]:
    """known: code -> {"name": ..., "price": shelf price at that store that day or None}.
    Picks, per item, the candidate that is a real product, preferring one whose shelf price
    equals the printed amount (or unit price, for weighed items)."""
    out = []
    for line in lines:
        d = line.as_dict()
        if line.kind == "item":
            real = [c for c in line.candidates if c in known]

            def score(c: str, line: Line = line) -> tuple:
                price = known[c].get("price")
                printed = line.unit_price if line.weight is not None else line.amount
                same_price = price is not None and printed is not None
                same_price = same_price and abs(price - printed) < 0.011
                return (same_price, c == line.code, line.reads.get(c, 0))

            if real:
                ranked = sorted(real, key=score, reverse=True)
                best = ranked[0]
                d.update(code=best, product=known[best]["name"], price=known[best].get("price"))
                if "product_id" in known[best]:
                    d["product_id"] = known[best]["product_id"]
                d["matched"] = "price agrees" if score(best)[0] else "product found"
                d["options"] = [{"code": c} | known[c] for c in ranked[:4]]
            else:
                d["matched"] = "unmatched"
        d.pop("candidates", None)
        d.pop("reads", None)
        out.append(d)
    _fill_missing_amounts(out)
    return out


def _fill_missing_amounts(out: list[dict]) -> None:
    """An item whose amount OCR could not read (faint print) takes the amount of the same
    item on a neighbouring line (a product bought twice is printed twice), else the store's
    shelf price that day. Either way it is marked as estimated, for the user to check."""
    for i, d in enumerate(out):
        if d["kind"] != "item" or d.get("amount") is not None or d.get("weight") is not None:
            continue
        twins = [
            n
            for n in out[max(0, i - 3) : i + 4]
            if n is not d
            and n["kind"] == "item"
            and n.get("code") == d.get("code")
            and n.get("amount") is not None
            and n.get("weight") is None
        ]
        if twins:
            d["amount"] = twins[0]["amount"]
        elif d.get("price") is not None:
            d["amount"] = d["price"]
        else:
            continue
        d["estimated"] = True
