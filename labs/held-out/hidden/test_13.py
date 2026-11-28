import pytest

from ledgerly.money import DECIMALS, format_money, parse_amount


def test_decimals():
    assert DECIMALS["JPY"] == 0
    assert DECIMALS["KWD"] == 3


def test_amounts_follow_the_currency():
    assert parse_amount("1500", "JPY") == 1500
    assert parse_amount("1.234", "KWD") == 1234
    assert format_money(1500, "JPY").endswith("1,500")
    assert format_money(1234, "KWD").endswith("1.234")
    with pytest.raises(ValueError):
        parse_amount("15.5", "JPY")
    assert parse_amount("12.50") == 1250
