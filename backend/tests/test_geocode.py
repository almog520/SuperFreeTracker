from sft.geocode import Geocoder, address_queries


class Offline:
    """A client that finds nothing, so tests never touch the network."""

    def get(self, *a, **k):
        class R:
            status_code = 200

            def raise_for_status(self):
                pass

            def json(self):
                return []

        return R()


def test_clean_address_formats():
    from sft.geocode import clean_address

    assert clean_address("אבן גבירול157", "תל אביב - יפו") == "אבן גבירול 157"
    assert clean_address("רח' דרויאנוב 5", "תל אביב - יפו") == "דרויאנוב 5"
    assert clean_address("שד` רוטשילד 14, תל אביב", "תל אביב - יפו") == "שדרות רוטשילד 14"
    assert clean_address("החשמונאים 84 פינת קרליבך", "תל אביב - יפו") == "החשמונאים 84"
    assert clean_address("הכשרת הישוב 3 , ראשון לציון , ישראל", "ראשון לציון") == "הכשרת הישוב 3"
    assert clean_address('הלח"י 28', "בני ברק") == "הלחי 28"


def test_address_queries_order():
    q = address_queries("121 שדרות ירושליים", "ראשון לציון")
    assert q[0] == ("121 שדרות ירושליים, ראשון לציון, ישראל", "address")
    assert q[1] == ("שדרות ירושליים 121, ראשון לציון, ישראל", "address")
    assert q[2] == ("שדרות ירושליים, ראשון לציון, ישראל", "street")
    q = address_queries("קניון חולון, גולדה מאיר 7 חולון", "חולון")
    assert q[0] == ("גולדה מאיר 7, חולון, ישראל", "address")
    assert q[1] == ("גולדה מאיר, חולון, ישראל", "street")


def test_store_rejects_far_address_and_falls_back_to_city(tmp_path, monkeypatch):
    g = Geocoder(client=Offline(), pause_s=0)
    g.cache = {
        "חולון, ישראל": [32.0108, 34.78],
        "הרצל 1, חולון, ישראל": [32.79, 34.99],  # Haifa: wrong match
    }
    point, precision = g.store("הרצל 1", "חולון")
    assert precision == "city" and point == (32.0108, 34.78)


def test_store_accepts_near_address():
    g = Geocoder(client=Offline(), pause_s=0)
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


def test_city_short():
    from sft.geocode import city_short

    assert city_short("תל אביב - יפו") == "תל אביב"
    assert city_short("יהוד-מונוסון") == "יהוד"
    assert city_short("חולון") == "חולון"


def test_store_tries_short_city_and_structured_search():
    g = Geocoder(client=Offline(), pause_s=0)
    g.cache = {
        "תל אביב - יפו, ישראל": [32.0853, 34.7818],
        "S|יהודה מכבי 81|תל אביב": [32.0905, 34.7795],
    }
    assert g.store("יהודה מכבי 81", "תל אביב - יפו") == ((32.0905, 34.7795), "address")


def _client(statuses):
    """An httpx client that answers with the given statuses in turn (200 finds Holon)."""
    import httpx

    calls = iter(statuses)

    def handler(request):
        status = next(calls)
        if status == "timeout":
            raise httpx.ReadTimeout("slow", request=request)
        body = [{"lat": "32.0108", "lon": "34.78"}] if status == 200 else []
        return httpx.Response(status, json=body)

    return httpx.Client(transport=httpx.MockTransport(handler))


def test_busy_nominatim_is_retried():
    g = Geocoder(client=_client([503, "timeout", 200]), pause_s=0)
    g.cache = {}
    g.retry_pause_s = 0
    assert g.city("חולון") == (32.0108, 34.78)
    assert g.lookups == 3 and g.failures == 0


def test_nominatim_down_gives_no_answer_and_caches_nothing():
    g = Geocoder(client=_client([503, 503, 503]), pause_s=0)
    g.cache = {}
    g.retry_pause_s = 0
    assert g.city("חולון") is None
    assert g.failures == 1 and "חולון, ישראל" not in g.cache
