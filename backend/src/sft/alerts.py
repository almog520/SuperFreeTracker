"""Price-drop alerts for the items on a shopping list.

An alert says: the cheapest price you can get for this item near you today is lower than the
cheapest regular price near you on an earlier day (``since``, the last time the app checked).

Example: on Dec 7 milk was ₪7.50 at best nearby. Today Shufersal Holon sells it at ₪6.90
(a regular price cut, or a deal open to the shopper). That is a drop of 8%, so it is an alert.

The rules, all pure functions here so they are easy to test:

- "today's price" at a branch is what the shopper would pay per unit for the quantity on the
  list, with the best deal open to their clubs (the same rules as /compare);
- fake deals (not below the branch's usual price of the last 30 days) don't count;
- a deal that was already running on ``since`` is not new, so it doesn't count either; a deal
  whose start the chain didn't publish counts (the app remembers what it already showed);
- only branches that sold the item on ``since`` count, so a branch that is new in the data
  (or an item new at a branch) is not mistaken for a drop;
- the drop must be at least ``min_drop_pct`` percent.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class Offer:
    """What a shopper pays per unit at one branch today."""

    store_id: int
    unit_price: int
    regular_price: int
    is_deal: bool
    deal_text: str | None = None
    deal_start: date | None = None
    verdict: str = "unknown"


@dataclass(frozen=True)
class Alert:
    product_id: int
    offer: Offer
    was_price: int
    was_store_id: int

    @property
    def saving(self) -> int:
        return self.was_price - self.offer.unit_price

    @property
    def drop_pct(self) -> float:
        return round(100 * self.saving / self.was_price, 1)

    @property
    def kind(self) -> str:
        return "deal" if self.offer.is_deal else "price_drop"


def counts(offer: Offer, since: date) -> Offer | None:
    """The offer as it counts for an alert: a fake or old deal falls back to the regular
    price at that branch."""
    if not offer.is_deal:
        return offer
    old = offer.deal_start is not None and offer.deal_start <= since
    if offer.verdict == "fake" or old:
        return Offer(offer.store_id, offer.regular_price, offer.regular_price, False)
    return offer


def find_drop(
    product_id: int,
    offers: list[Offer],
    before: dict[int, int],
    since: date,
    min_drop_pct: float,
) -> Alert | None:
    """The alert for one product, or None.

    ``offers``: today's offers at nearby branches. ``before``: regular price per branch on
    ``since``. Only branches that had a price on ``since`` set the old best price."""
    if not before:
        return None
    was_store, was = min(before.items(), key=lambda kv: (kv[1], kv[0]))
    kept = [o for o in (counts(o, since) for o in offers if o.store_id in before) if o]
    if not kept or was <= 0:
        return None
    best = min(kept, key=lambda o: (o.unit_price, o.store_id))
    alert = Alert(product_id, best, was, was_store)
    if alert.saving <= 0 or alert.drop_pct < min_drop_pct:
        return None
    return alert
