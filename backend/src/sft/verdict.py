"""Is a price a real deal? Milestone 13.

Compares today's price at a branch (the deal price if a deal applies, else the regular price)
with the branch's regular price over the last 30 days:

- ``great``: below the lowest regular price of the last 30 days
- ``real``: below the 30-day median
- ``fake``: a deal or a "drop" whose price is not below the 30-day median, e.g. the regular
  price was raised before the sale
- ``normal``: no deal, and the price is the usual one
- ``unknown``: under 7 days of history, too little to judge
"""

from __future__ import annotations

MIN_DAYS = 7


def verdict(price: int, has_deal: bool, stats: dict | None) -> str:
    if not stats or stats["days_known"] < MIN_DAYS:
        return "unknown"
    if price < stats["min"]:
        return "great"
    if price < stats["median"]:
        return "real"
    return "fake" if has_deal else "normal"
