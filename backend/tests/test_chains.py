from sft.chains import BY_KEY, CHAINS


def test_nine_chains_from_the_plan_plus_six_added_for_20_km():
    assert len(CHAINS) == 15
    assert len(BY_KEY) == 15
    assert BY_KEY["keshet-teamim"].kaggle_file("price_full") == "keshet/price_full_file_keshet.csv"


def test_keys_are_unique_and_slug_like():
    for c in CHAINS:
        assert c.key == c.key.lower()
        assert " " not in c.key


def test_known_chain_ids_are_gs1_prefixes():
    for c in CHAINS:
        if c.chain_id is not None:
            assert c.chain_id.isdigit() and len(c.chain_id) == 13


def test_geo_blocked_chains_read_from_kaggle():
    blocked = {c.key for c in CHAINS if c.geo_blocked}
    assert blocked == {"victory", "yeinot-bitan", "hatzi-hinam"}
    assert BY_KEY["hatzi-hinam"].kaggle_file("store") == "hazihinam/store_file_hazi_hinam.csv"
    assert (
        BY_KEY["victory"].kaggle_file("price_full")
        == "victorynewsource/price_full_file_victory_new_source.csv"
    )
    assert BY_KEY["shufersal"].source == "direct"
