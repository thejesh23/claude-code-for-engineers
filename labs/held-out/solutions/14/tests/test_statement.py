from ledgerly.ledger import Expense, Ledger
from ledgerly.statement import statement


def test_statement_adds_up():
    ledger = Ledger("USD", (Expense("asha", 900, ("asha", "ben", "chen"), "dinner"),))
    result = statement(ledger, "asha")
    assert (result.paid, result.share, result.net) == (900, 300, 600)
