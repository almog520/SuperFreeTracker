"""End-to-end run of scripts/load_stores.py against a real Postgres, with fake sources."""

import importlib.util
from pathlib import Path

import psycopg

import sft.geocode as geocode

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "load_stores.py"

HOLON = [32.0108, 34.78]
HAIFA = [32.794, 34.9896]


def load_script():
    spec = importlib.util.spec_from_file_location("load_stores", SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def store(code, city, address="סוקולוב 40", sub=("1", "ראשי")):
    return {
        "branch_code": code,
        "sub_chain_id": sub[0],
        "sub_chain_name": sub[1],
        "name": f"סניף {code}",
        "address": address,
        "city_raw": city,
        "zip_code": None,
    }


def run(mod, monkeypatch, tmp_path, stores_by_chain, fail=()):
    def fake_fetch(chain, api_holder):
        if chain.key in fail:
            raise RuntimeError("portal down")
        return [dict(s) for s in stores_by_chain.get(chain.key, [])]

    monkeypatch.setattr(mod, "fetch", fake_fetch)
    monkeypatch.setattr(
        mod, "load_localities", lambda: {"6600": {"he": "חולון"}, "4000": {"he": "חיפה"}}
    )
    monkeypatch.setattr(geocode, "CACHE_FILE", tmp_path / "cache.json")
    monkeypatch.setenv("OUT_DIR", str(tmp_path / "out"))
    monkeypatch.setattr(mod, "OUT", tmp_path / "out")

    class NoNetGeocoder(geocode.Geocoder):
        def __init__(self):
            super().__init__(client=None, pause_s=0)
            self.cache = {
                "חולון, ישראל": HOLON,
                "חיפה, ישראל": HAIFA,
                "סוקולוב 40, חולון, ישראל": [32.015, 34.775],
            }

        def lookup(self, query, structured=None):
            hit = self.cache.get(query)
            return tuple(hit) if hit else None

    monkeypatch.setattr(mod, "Geocoder", NoNetGeocoder)
    return mod.main()


def test_load_flags_area_and_deactivates_closed(db_url, monkeypatch, tmp_path):
    mod = load_script()
    first = {
        "shufersal": [store("1", "6600"), store("2", "4000"), store("3", "6600", "רחוב לא קיים 9")],
        "victory": [store("10", "6600")],
        "hatzi-hinam": [store("103", "", "https://shop.hazi-hinam.co.il/")],
    }
    assert run(mod, monkeypatch, tmp_path, first) == 0

    with psycopg.connect(db_url) as conn:
        rows = {
            r[0]: r[1:]
            for r in conn.execute(
                "select chain_key || ':' || branch_code, in_area, geo_precision, is_active,"
                " city_name from store"
            )
        }
        assert rows["shufersal:1"] == (True, "address", True, "חולון")
        assert rows["shufersal:2"] == (False, "city", True, "חיפה")
        assert rows["shufersal:3"] == (True, "city", True, "חולון")  # address not found
        assert conn.execute(
            "select is_online, in_area from store where chain_key = 'hatzi-hinam'"
        ).fetchone() == (True, False)
        assert conn.execute("select source from chain where chain_key='victory'").fetchone()[0] == (
            "kaggle"
        )
        settings = dict(conn.execute("select key, value from app_setting"))
        assert settings["area_radius_km"] == "10"

    # Second run: branch 2 closed; Victory's source fails, so its branches must stay active.
    second = {"shufersal": [store("1", "6600"), store("3", "6600")]}
    assert run(mod, monkeypatch, tmp_path, second, fail={"victory"}) == 1
    with psycopg.connect(db_url) as conn:
        active = dict(
            conn.execute("select chain_key || ':' || branch_code, is_active from store").fetchall()
        )
        assert active == {
            "shufersal:1": True,
            "shufersal:2": False,
            "shufersal:3": True,
            "victory:10": True,
            "hatzi-hinam:103": False,
        }


def test_radius_override_from_environment(db_url, monkeypatch, tmp_path):
    mod = load_script()
    monkeypatch.setenv("AREA_RADIUS_KM", "0.1")
    assert run(mod, monkeypatch, tmp_path, {"shufersal": [store("1", "6600")]}) == 0
    with psycopg.connect(db_url) as conn:
        assert conn.execute("select in_area from store").fetchone()[0] is False


def test_pharmacy_sector_and_branch_cap(db_url, monkeypatch, tmp_path):
    mod = load_script()
    from dataclasses import replace

    pharm_chain = next(c for c in mod.CHAINS if c.key == "super-pharm")
    monkeypatch.setattr(mod, "CHAINS", (replace(pharm_chain, max_branches=1),))
    # Branch 1 is at the address (about 0.6 km away), branch 2 at the city centre (0 km).
    pharm = [store("1", "6600"), store("2", "6600", "רחוב לא קיים 9")]
    assert run(mod, monkeypatch, tmp_path, {"super-pharm": pharm}) == 0
    with psycopg.connect(db_url) as conn:
        assert conn.execute(
            "select sector from chain where chain_key = 'super-pharm'"
        ).fetchone() == ("pharmacy",)
        assert dict(
            conn.execute("select branch_code, in_area from store where chain_key = 'super-pharm'")
        ) == {"1": False, "2": True}  # only the nearest one is kept
    assert "1 more left out" in (tmp_path / "out" / "report.md").read_text(encoding="utf-8")


def test_cap_branches_keeps_the_nearest():
    mod = load_script()
    stores = [
        {"in_area": True, "distance_km": 3.0},
        {"in_area": True, "distance_km": 1.0},
        {"in_area": False, "distance_km": 0.5},
        {"in_area": True, "distance_km": 2.0},
    ]
    assert mod.cap_branches(stores, None) == 0
    assert mod.cap_branches(stores, 2) == 1
    assert [s["in_area"] for s in stores] == [False, True, False, True]


def test_a_chain_whose_write_fails_does_not_undo_the_chains_before_it(
    db_url, monkeypatch, tmp_path
):
    """The database dropping the connection during a later chain (as after Super-Pharm's long
    download) used to roll back every chain written before it in the same run."""
    mod = load_script()
    real_write = mod.write_chain

    def flaky_write(chain, stores):
        if chain.key == "victory":
            raise psycopg.OperationalError("server closed the connection unexpectedly")
        return real_write(chain, stores)

    monkeypatch.setattr(mod, "write_chain", flaky_write)
    stores = {"shufersal": [store("1", "6600")], "victory": [store("7", "6600")]}
    assert run(mod, monkeypatch, tmp_path, stores) == 1  # one chain failed
    with psycopg.connect(db_url) as conn:
        kept = conn.execute("select chain_key from store order by 1").fetchall()
    assert kept == [("shufersal",)]
