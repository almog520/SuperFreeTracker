from pathlib import Path

from sft.sources import kaggle_csv_filtered, norm_code


def test_norm_code():
    assert norm_code("001") == "1"
    assert norm_code(" 6600 ") == "6600"
    assert norm_code("6600.0") == "6600"
    assert norm_code("חולון") == "חולון"
    assert norm_code(None) == ""


def test_fill_file_columns_carries_file_name_down():
    import pandas as pd

    from sft.sources import fill_file_columns

    df = pd.DataFrame(
        {
            "file_name": ["A", None, None, "B", None],
            "subchainid": ["1", None, None, "2", None],
            "storeid": ["1", "2", "3", "1", "2"],
            "address": ["x", None, "z", "x", None],
        }
    )
    out = fill_file_columns(df)
    assert list(out["file_name"]) == ["A", "A", "A", "B", "B"]
    assert list(out["subchainid"]) == ["1", "1", "1", "2", "2"]
    assert out["address"].isna().sum() == 2  # store-level columns are not filled


class FakeKaggle:
    """Serves one CSV text for any file, and records the dataset spec asked for."""

    def __init__(self, text):
        self.text, self.specs = text, []

    def dataset_download_file(self, spec, file_name, path, force=True, unzip=True):
        self.specs.append(spec)
        (Path(path) / "f.csv").write_text(self.text, encoding="utf-8")


PRICE_CSV = """file_name,storeid,itemcode,itemname,itemprice
PriceFull7290000000003-001-005-20261210-020000.gz.xml,5,7290000000015,חלב,7.90
,,7290000000022,לחם,10.00
PriceFull7290000000003-001-005-20261211-020000.gz.xml,5,7290000000015,חלב,7.50
PriceFull7290000000003-001-005-20261211-090000.gz.xml,5,7290000000015,חלב,7.40
,,7290000000022,לחם,9.90
PriceFull7290000000003-001-009-20261211-020000.gz.xml,9,7290000000015,חלב,8.00
"""


def test_kaggle_csv_filtered_carries_file_columns_across_chunks():
    api = FakeKaggle(PRICE_CSV)
    df = kaggle_csv_filtered(
        api, "x.csv", ["file_name", "storeid", "itemcode", "itemprice"],
        lambda c: c["storeid"] == "5", extra_file_columns=("storeid",), version=742,
        chunk_rows=1,
    )  # fmt: skip
    assert api.specs == ["erlichsefi/israeli-supermarkets-2024/742"]
    assert len(df) == 5  # the blank-storeid rows belong to branch 5's files
    assert df["file_name"].iloc[1].endswith("20261210-020000.gz.xml")


def test_kaggle_snapshots_one_per_day():
    from sft.chains import BY_KEY
    from sft.prices import snapshots_kaggle

    chain = BY_KEY["victory"]
    snaps = list(snapshots_kaggle(chain, {"5"}, FakeKaggle(PRICE_CSV), all_days=True))
    assert [(s.branch_code, str(s.price_date), len(s.lines)) for s in snaps] == [
        ("5", "2026-12-10", 2),
        ("5", "2026-12-11", 2),  # the day's newest file
    ]
    assert snaps[1].lines[0].price == 740
    newest = list(snapshots_kaggle(chain, {"5", "7"}, FakeKaggle(PRICE_CSV)))
    assert isinstance(newest[0], LookupError) and "7" in str(newest[0])
    assert [str(s.price_date) for s in newest[1:]] == ["2026-12-11"]


_DATES = "2026-12-01 00:00:00,2099-01-01 00:00:00,0,0,"
PROMO_CSV = (
    "file_name,storeid,promotionid,promotiondescription,promotionstartdatetime,"
    "promotionenddatetime,clubid,additionaliscoupon,groups\n"
    f"PromoFull7290172900007-001-005-20261210-020000.gz.xml,5,P1,שמפו 1+1,{_DATES}\n"
    f",,P2,קרם,{_DATES}\n"
    f"PromoFull7290172900007-001-009-20261210-020000.gz.xml,9,P9,אחר,{_DATES}\n"
    f"PromoFull7290172900007-001-005-20261211-020000.gz.xml,5,P3,סבון,{_DATES}\n"
)


def test_kaggle_promos_are_read_in_chunks_per_branch(monkeypatch):
    import sft.sources
    from sft.chains import BY_KEY
    from sft.promos import snapshots_kaggle

    real = sft.sources.kaggle_csv_filtered

    def tiny_chunks(*args, **kwargs):
        return real(*args, **kwargs, chunk_rows=1)

    monkeypatch.setattr(sft.sources, "kaggle_csv_filtered", tiny_chunks)
    out = list(snapshots_kaggle(BY_KEY["super-pharm"], {"5", "7"}, FakeKaggle(PROMO_CSV)))
    assert isinstance(out[0], LookupError) and "7" in str(out[0])
    (snap,) = out[1:]
    assert (snap.branch_code, str(snap.day)) == ("5", "2026-12-11")  # newest file only
    assert [p.promotion_id for p in snap.promos] == ["P3"]


def test_new_style_kaggle_token_moves_to_kaggle_api_token():
    from sft.sources import use_kaggle_access_token

    token = "KGAT_" + "0" * 32
    env = {"KAGGLE_USERNAME": "me", "KAGGLE_KEY": token}
    use_kaggle_access_token(env)
    assert env == {"KAGGLE_USERNAME": "me", "KAGGLE_API_TOKEN": token}

    legacy = {"KAGGLE_USERNAME": "me", "KAGGLE_KEY": "a" * 32}
    use_kaggle_access_token(legacy)
    assert legacy == {"KAGGLE_USERNAME": "me", "KAGGLE_KEY": "a" * 32}
