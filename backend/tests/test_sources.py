from sft.sources import norm_code


def test_norm_code():
    assert norm_code("001") == "1"
    assert norm_code(" 6600 ") == "6600"
    assert norm_code("6600.0") == "6600"
    assert norm_code("חולון") == "חולון"
    assert norm_code(None) == ""
