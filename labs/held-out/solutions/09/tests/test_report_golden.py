from ledgerly.ledger import Expense, Ledger
from ledgerly.report import render

LEDGER = Ledger("USD", (Expense("asha", 1250, ("asha", "ben"), "a note long enough to be cut off in a narrow report"),))


def test_narrow_report_cuts_the_note():
    assert render(LEDGER, width=24).splitlines()[2] == "1. asha (a not... $12.50"
