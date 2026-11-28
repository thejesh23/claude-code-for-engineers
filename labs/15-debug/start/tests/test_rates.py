from decimal import Decimal

import pytest

from ledgerly.rates import convert


def test_agreed_rate_for_one_trip():
    assert convert(10000, "EUR", overrides={"EUR": Decimal("1.10")}) == 11000


def test_default_rate():
    assert convert(10000, "EUR") == 10800


def test_unknown_currency():
    with pytest.raises(ValueError):
        convert(100, "XXX")
