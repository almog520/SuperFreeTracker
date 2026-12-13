"""The backfill script, end to end against a real Postgres, with a fake Kaggle."""

import importlib.util
from datetime import date
from pathlib import Path

import psycopg

from sft.migrate import migrate

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "backfill_prices.py"

# version -> CSV text; each version holds two days, overlapping the next one.
VERSIONS = {
    740: """file_name,storeid,itemcode,itemname,itemprice
PriceFull7290696200003-001-005-20261201-020000.gz.xml,5,7290000000015,חלב,7.90
PriceFull7290696200003-001-005-20261202-020000.gz.xml,5,7290000000015,חלב,7.50
""",
    741: """file_name,storeid,itemcode,itemname,itemprice
PriceFull7290696200003-001-005-20261202-020000.gz.xml,5,7290000000015,חלב,7.50
PriceFull7290696200003-001-005-20261203-020000.gz.xml,5,7290000000015,חלב,7.50
,,7290000000022,לחם,10.00
""",
}


class FakeKaggle:
    def dataset_download_file(self, spec, file_name, path, force=True, unzip=True):
        version = int(spec.rsplit("/", 1)[1])
        (Path(path) / "f.csv").write_text(VERSIONS[version], encoding="utf-8")


def load_script(monkeypatch):
    spec = importlib.util.spec_from_file_location("backfill_prices", SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    monkeypatch.setattr(mod, "kaggle_api", FakeKaggle)
    monkeypatch.setattr(mod, "kaggle_versions", lambda api: sorted(VERSIONS))
    return mod


def test_backfill_replays_days_and_reset(db_url, monkeypatch, tmp_path):
    with psycopg.connect(db_url) as c:
        migrate(c)
        c.execute("insert into chain values ('victory', 'Victory', 'ויקטורי', null, 'kaggle')")
        c.execute(
            "insert into store (chain_key, branch_code, in_area, is_active)"
            " values ('victory', '5', true, true)"
        )
        # Today's prices are already loaded: older days would be refused without RESET.
        c.execute("insert into price_load values (1, '2026-12-13', 'today.xml', 1, 1, now())")
        c.commit()
    mod = load_script(monkeypatch)
    monkeypatch.setattr(mod, "OUT", tmp_path)
    monkeypatch.setenv("CHAINS", "victory")

    monkeypatch.setenv("RESET", "false")
    assert mod.main() == 0
    with psycopg.connect(db_url) as c:
        assert c.execute("select count(*) from price_history").fetchone()[0] == 0

    monkeypatch.setenv("RESET", "true")
    assert mod.main() == 0
    with psycopg.connect(db_url) as c:
        hist = c.execute(
            "select p.name_he, h.price_agorot, h.valid_from, h.valid_to from price_history h"
            " join product p using (product_id) order by 1, 3"
        ).fetchall()
        days = [d for (d,) in c.execute("select price_date from price_load order by 1")]
    assert hist == [
        ("חלב", 790, date(2026, 12, 1), date(2026, 12, 2)),
        ("חלב", 750, date(2026, 12, 2), None),
        ("לחם", 1000, date(2026, 12, 3), None),
    ]
    assert days == [date(2026, 12, 1), date(2026, 12, 2), date(2026, 12, 3)]
    report = (tmp_path / "report-victory.md").read_text(encoding="utf-8")
    assert "| Victory | 741 | 2026-12-02 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |" in report


def test_parse_versions(monkeypatch):
    mod = load_script(monkeypatch)
    assert mod.parse_versions("", [740, 741, 742]) == [740, 741, 742]
    assert mod.parse_versions("741-749", [740, 741, 742]) == [741, 742]
    assert mod.parse_versions("740", [740, 741]) == [740]


def test_reset_keeps_history_when_kaggle_has_no_file(db_url, monkeypatch, tmp_path):
    with psycopg.connect(db_url) as c:
        migrate(c)
        c.execute("insert into chain values ('victory', 'Victory', 'ויקטורי', null, 'kaggle')")
        c.execute(
            "insert into store (chain_key, branch_code, in_area, is_active)"
            " values ('victory', '5', true, true)"
        )
        c.execute("insert into price_load values (1, '2026-12-13', 'today.xml', 1, 1, now())")
        c.commit()

    class NoFiles:
        def dataset_download_file(self, *args, **kwargs):
            raise RuntimeError("404 file not found")

    mod = load_script(monkeypatch)
    monkeypatch.setattr(mod, "kaggle_api", NoFiles)
    monkeypatch.setattr(mod, "OUT", tmp_path)
    monkeypatch.setenv("CHAINS", "victory")
    monkeypatch.setenv("RESET", "true")
    assert mod.main() == 0
    with psycopg.connect(db_url) as c:
        assert c.execute("select count(*) from price_load").fetchone()[0] == 1
    assert "404 file not found" in (tmp_path / "report-victory.md").read_text(encoding="utf-8")
