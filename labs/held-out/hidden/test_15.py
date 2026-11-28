from decimal import Decimal

from ledgerly import rates
from ledgerly.rates import DEFAULT_RATES, convert, rates_with


def test_an_override_does_not_leak_into_the_defaults():
    before = dict(DEFAULT_RATES)
    assert convert(10000, "EUR", overrides={"EUR": Decimal("1.10")}) == 11000
    assert DEFAULT_RATES == before
    assert convert(10000, "EUR") == 10800


def test_rates_with_returns_the_override_and_leaves_its_base_alone():
    base = {"USD": Decimal("1"), "EUR": Decimal("1.08")}
    changed = rates_with({"EUR": Decimal("2")}, base)
    assert changed["EUR"] == Decimal("2")
    assert base["EUR"] == Decimal("1.08")
    assert rates.DEFAULT_RATES["EUR"] == Decimal("1.08")


def test_any_order():
    for _ in range(3):
        assert convert(10000, "EUR") == 10800
        assert convert(5000, "EUR", overrides={"EUR": Decimal("1.20")}) == 6000
        assert convert(10000, "INR") == 120
