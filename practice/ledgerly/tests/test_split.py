import pytest

from ledgerly.split import allocate, split_even


def test_allocate_adds_up():
    assert allocate(100, 3) == [34, 33, 33]
    assert sum(allocate(1001, 7)) == 1001


def test_split_even_is_alphabetical():
    assert split_even(100, ["chen", "asha", "ben"]) == {"asha": 34, "ben": 33, "chen": 33}


def test_split_even_rejects_bad_members():
    with pytest.raises(ValueError):
        split_even(100, [])
    with pytest.raises(ValueError):
        split_even(100, ["asha", "asha"])
