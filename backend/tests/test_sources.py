from sft.sources import norm_code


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
