from ledgerly.money import parse_amount


def test_parse_amount_accepts_thousands_separator():
    assert parse_amount("1,234.50") == 123450
