import pytest

from ledgerly.money import parse_amount


@pytest.mark.parametrize(
    ("text", "minor"),
    [("1,234.50", 123450), ("12,345,678.90", 1234567890), ("1,000", 100000), ("-2,500.75", -250075), ("999.99", 99999)],
)
def test_grouped_amounts(text, minor):
    assert parse_amount(text) == minor


@pytest.mark.parametrize("text", ["", "abc", "12.345", "1,234.567", ",", "12,34", "1,2,3", "1,,000", ",123"])
def test_still_rejects(text):
    with pytest.raises(ValueError):
        parse_amount(text)
