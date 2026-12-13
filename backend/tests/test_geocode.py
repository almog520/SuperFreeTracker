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
