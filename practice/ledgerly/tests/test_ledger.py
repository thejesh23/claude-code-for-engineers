from pathlib import Path

import pytest

from ledgerly.ledger import balances, load_csv

TRIP = Path(__file__).parent.parent / "data" / "trip.csv"


def test_load_csv():
    ledger = load_csv(TRIP)
    assert len(ledger.expenses) == 5
    assert ledger.expenses[2].members == ("ben", "chen")
    assert ledger.expenses[0].note == "cabin"


def test_balances_add_up_to_zero():
    assert sum(balances(load_csv(TRIP)).values()) == 0


def test_bad_amount_names_the_line(tmp_path):
    bad = tmp_path / "bad.csv"
    bad.write_text("payer,amount,members,note\nasha,12.345,asha;ben,x\n")
    with pytest.raises(ValueError, match="bad.csv line 2"):
        load_csv(bad)
