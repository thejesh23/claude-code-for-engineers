import pytest

from ledgerly.split import split_even, split_weighted


def test_payer_absorbs_the_leftover():
    # The team's decision: everyone's share is rounded down, and the payer takes what is left.
    assert split_weighted(1000, {"asha": 1, "ben": 1, "chen": 1}, payer="chen") == {
        "asha": 333,
        "ben": 333,
        "chen": 334,
    }
    assert split_weighted(1000, {"asha": 1, "ben": 1, "chen": 1}, payer="ben") == {"asha": 333, "ben": 334, "chen": 333}
    assert split_weighted(100, {"asha": 3, "ben": 3, "chen": 1}, payer="chen") == {"asha": 42, "ben": 42, "chen": 16}


def test_always_adds_up():
    for total in range(0, 400, 7):
        shares = split_weighted(total, {"a": 5, "b": 2, "c": 1, "d": 1}, payer="b")
        assert sum(shares.values()) == total
        assert list(shares) == ["a", "b", "c", "d"]


@pytest.mark.parametrize("weights", [{"asha": 0, "ben": 1}, {"asha": -1, "ben": 2}])
def test_weights_must_be_positive(weights):
    # The team's second decision.
    with pytest.raises(ValueError):
        split_weighted(100, weights, payer="ben")


def test_spec_errors():
    with pytest.raises(ValueError):
        split_weighted(100, {}, payer="asha")
    with pytest.raises(ValueError):
        split_weighted(100, {"asha": 1}, payer="ben")


def test_split_even_did_not_change():
    assert split_even(100, ["chen", "asha", "ben"]) == {"asha": 34, "ben": 33, "chen": 33}
