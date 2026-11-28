from ledgerly.money import parse_amount


def test_currencies_without_two_decimals():
    assert parse_amount("1500", "JPY") == 1500
    assert parse_amount("1.234", "KWD") == 1234
