from datetime import date

from sft.alerts import Offer, find_drop

SINCE = date(2026, 12, 7)


def offer(store, price, regular=None, deal=False, start=None, verdict="real"):
    return Offer(store, price, regular or price, deal, "deal" if deal else None, start, verdict)


def test_regular_price_cut_is_an_alert():
    a = find_drop(1, [offer(1, 690), offer(2, 750)], {1: 790, 2: 750}, SINCE, 5)
    assert (a.offer.store_id, a.was_price, a.was_store_id, a.saving) == (1, 750, 2, 60)
    assert a.kind == "price_drop" and a.drop_pct == 8.0


def test_drop_below_threshold_or_not_cheaper_than_best_before():
    assert find_drop(1, [offer(1, 740)], {1: 750}, SINCE, 5) is None  # 1.3%
    # Branch 1 fell from 9.00 to 8.00, but 7.50 was already on offer nearby.
    assert find_drop(1, [offer(1, 800), offer(2, 750)], {1: 900, 2: 750}, SINCE, 0) is None


def test_no_history_no_alert():
    assert find_drop(1, [offer(1, 500)], {}, SINCE, 5) is None


def test_deals_new_old_and_fake():
    new = offer(1, 600, 800, deal=True, start=date(2026, 12, 10))
    assert find_drop(1, [new], {1: 800}, SINCE, 5).kind == "deal"
    unknown_start = offer(1, 600, 800, deal=True)
    assert find_drop(1, [unknown_start], {1: 800}, SINCE, 5).offer.unit_price == 600
    old = offer(1, 600, 800, deal=True, start=date(2026, 12, 1))
    assert find_drop(1, [old], {1: 800}, SINCE, 5) is None
    fake = offer(1, 600, 650, deal=True, verdict="fake")
    a = find_drop(1, [fake], {1: 800}, SINCE, 5)  # falls back to the regular 6.50: still a drop
    assert (a.kind, a.offer.unit_price) == ("price_drop", 650)


def test_branch_new_in_the_data_is_not_a_drop():
    assert find_drop(1, [offer(1, 1000), offer(2, 900)], {1: 1000}, SINCE, 5) is None
