from sft.chains import BY_KEY, CHAINS


def test_ten_chains_from_the_plan():
    assert len(CHAINS) == 10
    assert len(BY_KEY) == 10


def test_keys_are_unique_and_slug_like():
    for c in CHAINS:
        assert c.key == c.key.lower()
        assert " " not in c.key


def test_known_chain_ids_are_gs1_prefixes():
    for c in CHAINS:
        if c.chain_id is not None:
            assert c.chain_id.isdigit() and len(c.chain_id) == 13
