from pathlib import Path

from ledgerly.cli import main
from ledgerly.ledger import Expense, Ledger, balances, load_csv
from ledgerly.statement import statement

TRIP = Path.cwd() / "data" / "trip.csv"


def test_net_is_the_members_balance():
    ledger = load_csv(TRIP)
    for member, balance in balances(ledger).items():
        result = statement(ledger, member)
        assert result.member == member
        assert result.net == balance == result.paid - result.share


def test_lines_are_the_expenses_the_member_shares():
    result = statement(load_csv(TRIP), "dev")
    assert tuple(tuple(line) for line in result.lines) == (("firewood", 468), ("boat hire", 2500))
    assert (result.paid, result.share, result.net) == (10000, 2968, 7032)


def test_someone_who_only_paid_still_gets_a_statement():
    ledger = Ledger("USD", (Expense("zed", 900, ("asha", "ben", "chen"), "taxi"),))
    result = statement(ledger, "zed")
    assert (result.paid, result.share, result.net, tuple(result.lines)) == (900, 0, 900, ())


def test_command_prints_money(capsys):
    assert main(["statement", str(TRIP), "--member", "dev"]) == 0
    out = capsys.readouterr().out
    assert "$100.00" in out and "$29.68" in out and "$70.32" in out
    assert "firewood" in out and "boat hire" in out


def exit_code(argv):
    """What the command exits with, whether it returns the code or lets argparse raise SystemExit."""
    try:
        return main(argv)
    except SystemExit as stop:
        return stop.code


def test_command_rejects_an_unknown_member(capsys):
    assert exit_code(["statement", str(TRIP), "--member", "nobody"]) == 2
    captured = capsys.readouterr()
    assert "nobody" in captured.err
    assert captured.out == ""


def test_other_commands_still_work(capsys):
    assert main(["balances", str(TRIP)]) == 0
    assert "asha: $128.62" in capsys.readouterr().out
