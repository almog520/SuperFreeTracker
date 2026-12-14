from sft.verdict import verdict

S = {"min": 690, "max": 990, "median": 790, "days_known": 30}


def test_verdicts():
    assert verdict(590, True, S) == "great"  # below every price of the month
    assert verdict(700, True, S) == "real"  # below the usual price
    assert verdict(790, True, S) == "fake"  # "sale" at the usual price
    assert verdict(850, True, S) == "fake"
    assert verdict(790, False, S) == "normal"
    assert verdict(700, False, S) == "real"  # a regular price drop
    assert verdict(500, True, S | {"days_known": 6}) == "unknown"
    assert verdict(500, True, None) == "unknown"
