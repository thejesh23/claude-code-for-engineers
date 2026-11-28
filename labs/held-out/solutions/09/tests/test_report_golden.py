from ledgerly.ledger import Expense, Ledger
from ledgerly.report import render

LEDGER = Ledger(
    "USD",
    (
        Expense("asha", 1250, ("asha", "ben"), "a note long enough to be cut off in a narrow report"),
        Expense("ben", 300, ("ben",), ""),
    ),
)

# What render() printed before the refactor, recorded exactly.
GOLDEN = {
    "narrow": (
        {"width": 24},
        "EXPENSES\n------------------------\n1. asha (a not... $12.50\n2. ben             $3.00\n------------------------\nTotal             $15.50\n\nBALANCES\n------------------------\nasha is owed       $6.25\nben owes           $6.25\n\nSETTLE UP\n------------------------\nben -> asha        $6.25\n",
    ),
    "top": (
        {"top": 1},
        "EXPENSES\n----------------------------------------\n1. asha (a note long enough to... $12.50\n----------------------------------------\nTop 1 of 2                        $12.50\n\nBALANCES\n----------------------------------------\nasha is owed                       $6.25\nben owes                           $6.25\n\nSETTLE UP\n----------------------------------------\nben -> asha                        $6.25\n",
    ),
    "plain": (
        {"show_notes": False},
        "EXPENSES\n----------------------------------------\n1. asha                           $12.50\n2. ben                             $3.00\n----------------------------------------\nTotal                             $15.50\n\nBALANCES\n----------------------------------------\nasha is owed                       $6.25\nben owes                           $6.25\n\nSETTLE UP\n----------------------------------------\nben -> asha                        $6.25\n",
    ),
}


def test_output_is_unchanged():
    for name, (options, expected) in GOLDEN.items():
        assert render(LEDGER, **options) == expected, name
