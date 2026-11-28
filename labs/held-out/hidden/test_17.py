from ledgerly.money import format_money


def test_both_features_together():
    assert format_money(-123456, accounting=True, separator=" ") == "($1 234.56)"
    assert format_money(-123456, separator=" ") == "-$1 234.56"
    assert format_money(123456, accounting=True) == "$1,234.56"


def test_nothing_else_changed():
    assert format_money(123456) == "$1,234.56"
    assert format_money(-500) == "-$5.00"
    assert format_money(1999, "EUR") == "€19.99"
    assert format_money(5) == "$0.05"
