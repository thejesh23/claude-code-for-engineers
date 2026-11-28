from ledgerly.ledger import Expense, Ledger
from ledgerly.summary import render, summarise

LEDGER = Ledger("USD", (Expense("asha", 900, ("asha", "ben", "chen"), "dinner"), Expense("ben", 300, ("ben",), "taxi")))


def test_summarise():
    assert summarise(LEDGER) == [("asha", 900, 300), ("ben", 300, 600), ("chen", 0, 300)]


def test_render_has_a_row_per_member():
    lines = render(LEDGER).splitlines()
    assert lines[0].split() == ["MEMBER", "PAID", "SHARE"]
    assert lines[1].split() == ["asha", "$9.00", "$3.00"]
