from sft.geocode import Geocoder, address_queries


def test_address_queries_drop_city_and_try_numbered_part():
    q = address_queries("קניון חולון, גולדה מאיר 7 חולון", "חולון")
    assert q[0] == "קניון, גולדה מאיר 7, חולון, ישראל"
    assert q[1] == "גולדה מאיר 7, חולון, ישראל"


def test_store_rejects_far_address_and_falls_back_to_city(tmp_path, monkeypatch):
    g = Geocoder(client=object(), pause_s=0)
    g.cache = {
        "חולון, ישראל": [32.0108, 34.78],
        "הרצל 1, חולון, ישראל": [32.79, 34.99],  # Haifa: wrong match
    }
    point, precision = g.store("הרצל 1", "חולון")
    assert precision == "city" and point == (32.0108, 34.78)


def test_store_accepts_near_address():
    g = Geocoder(client=object(), pause_s=0)
    g.cache = {"חולון, ישראל": [32.0108, 34.78], "סוקולוב 40, חולון, ישראל": [32.015, 34.775]}
    assert g.store("סוקולוב 40", "חולון") == ((32.015, 34.775), "address")


LOC = {
    "6600": {"he": "חולון"},
    "6200": {"he": "בת ים"},
    "565": {"he": "אזור"},
    "5000": {"he": "תל אביב - יפו"},
    "2400": {"he": "אור יהודה"},
}


def test_resolve_city_by_code():
    from sft.geocode import resolve_city

    assert resolve_city("6600", LOC) == ("6600", "חולון")
    assert resolve_city("6600.0", LOC) == ("6600", "חולון")


def test_resolve_city_from_address_when_code_is_zero():
    from sft.geocode import resolve_city

    assert resolve_city("0", LOC, "בת ים", "יוחננוף") == ("6200", "בת ים")
    assert resolve_city("0", LOC, "אור יהודה", None) == ("2400", "אור יהודה")
    assert resolve_city("0", LOC, "דיזנגוף 50, תל אביב", None) == ("5000", "תל אביב - יפו")


def test_industrial_zone_is_not_azor():
    from sft.geocode import resolve_city

    assert resolve_city("0", LOC, "רחוב המפוח 11, אזור התעשיה", "יוחננוף מפוח") == (None, None)
    assert resolve_city("0", LOC, "אזור, הרצל 5", None) == ("565", "אזור")


def test_unknown_stays_unknown():
    from sft.geocode import resolve_city

    assert resolve_city("0", LOC, "unknown", None) == (None, None)
    assert resolve_city(None, LOC) == (None, None)


def test_is_online():
    from sft.geocode import is_online

    assert is_online("חצי חינם משלוחים", "https://shop.hazi-hinam.co.il/", None)
    assert is_online("סניף", "רחוב 1", "וולט")
    assert not is_online("שופרסל דיל חולון", "סוקולוב 40", "שופרסל דיל")
