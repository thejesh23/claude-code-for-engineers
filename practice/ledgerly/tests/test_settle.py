import pytest

from ledgerly.settle import Transfer, suggest


def test_two_people():
    assert suggest({"asha": 500, "ben": -500}) == [Transfer("ben", "asha", 500)]


def test_biggest_debt_pays_biggest_credit_first():
    transfers = suggest({"asha": 700, "ben": -400, "chen": 200, "dev": -500})
    assert transfers[0] == Transfer("dev", "asha", 500)
    assert sum(t.amount for t in transfers) == 900


def test_suggest_is_deterministic():
    one = suggest({"asha": 300, "ben": -150, "chen": -150})
    two = suggest({"chen": -150, "ben": -150, "asha": 300})
    assert one == two == [Transfer("ben", "asha", 150), Transfer("chen", "asha", 150)]


def test_unbalanced_is_an_error():
    with pytest.raises(ValueError):
        suggest({"asha": 100})
