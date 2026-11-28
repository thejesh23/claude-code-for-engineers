import pytest

from ledgerly.money import format_money, parse_amount


@pytest.mark.parametrize(("text", "minor"), [("12.50", 1250), ("7", 700), (" 0.05 ", 5), ("-3.20", -320)])
def test_parse_amount(text, minor):
    assert parse_amount(text) == minor


@pytest.mark.parametrize("text", ["", "abc", "12.345", "nan", "inf"])
def test_parse_amount_rejects(text):
    with pytest.raises(ValueError):
        parse_amount(text)


def test_format_money():
    assert format_money(123456) == "$1,234.56"
    assert format_money(5) == "$0.05"
    assert format_money(-500) == "-$5.00"
    assert format_money(1999, "EUR") == "€19.99"
    assert format_money(1999, "CHF") == "CHF 19.99"
