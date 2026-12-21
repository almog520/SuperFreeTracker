from sft.chains import BY_KEY, CHAINS, SECTORS


def test_nine_chains_from_the_plan_plus_super_pharm_and_six_added_dec_2026():
    assert len(CHAINS) == 16
    assert len(BY_KEY) == 16
    assert BY_KEY["keshet-teamim"].kaggle_file("price_full") == "keshet/price_full_file_keshet.csv"
    assert BY_KEY["good-pharm"].sector == "pharmacy"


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
    assert blocked == {"victory", "yeinot-bitan", "hatzi-hinam", "super-pharm"}
    assert BY_KEY["hatzi-hinam"].kaggle_file("store") == "hazihinam/store_file_hazi_hinam.csv"
    assert (
        BY_KEY["victory"].kaggle_file("price_full")
        == "victorynewsource/price_full_file_victory_new_source.csv"
    )
    assert BY_KEY["shufersal"].source == "direct"


def test_super_pharm_is_a_capped_pharmacy_from_kaggle():
    sp = BY_KEY["super-pharm"]
    assert sp.sector == "pharmacy" and sp.source == "kaggle"
    assert sp.kaggle_file("price_full") == "superpharm/price_full_file_super_pharm.csv"
    assert sp.kaggle_file("promo_full") == "superpharm/promo_full_file_super_pharm.csv"
    assert sp.max_branches == 10
    assert {c.sector for c in CHAINS} <= set(SECTORS)
    assert all(c.max_branches is None for c in CHAINS if c.key != "super-pharm")


def _stats(name, branches, loaded, errors, unlisted):
    from collections import defaultdict

    s = defaultdict(int, name=name, errors=errors, branches=branches, loaded=loaded)
    s["unlisted"] = unlisted
    return s


def test_failed_chains_ignores_files_not_listed_yet_and_known_issues():
    from sft.chains import failed_chains

    stats = {
        # Fresh Market's morning: the portal lists no files yet. Not a failure.
        "fresh-market": _stats("Fresh Market", 11, 0, ["no PriceFull file listed"] * 11, 11),
        # A portal outage: the whole chain failed.
        "tiv-taam": _stats("Tiv Taam", 24, 0, ["chain failed: PortalError: timed out"], 0),
        # Some branches loaded: fine.
        "rami-levy": _stats("Rami Levy", 14, 13, ["no PriceFull file listed"], 1),
        # Known issue: reported as a warning by the loaders, not a failure.
        "super-yuda": _stats("Super Yuda", 17, 0, ["chain failed: login rejected"], 0),
        # No in-area branches.
        "osher-ad": _stats("Osher Ad", 0, 0, [], 0),
    }
    assert BY_KEY["super-yuda"].known_issue
    assert failed_chains(stats) == ["Tiv Taam"]
