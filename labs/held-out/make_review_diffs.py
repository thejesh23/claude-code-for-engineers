"""Write the six diffs for Lab 06 from the practice project as it is on main.

    uv run python labs/held-out/make_review_diffs.py

Each case is a request, what the agent said when it finished, and its diff.
tests/test_review_diffs.py fails if the committed diffs drift from this file.
"""

from __future__ import annotations

import difflib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
WORK = ROOT / "practice" / "ledgerly"
OUT = ROOT / "labs" / "06-review-gym" / "start" / "review"

SETTLE_FIX = (
    "        elif owed == 0:\n            d += 1\n",
    "        if owed == 0:\n            d += 1\n",
)

CASES = {
    "A": {
        "request": "Fix the bug in ISSUE.md: `settle` prints a payment of $0.00 when one person owes exactly "
        "what another is owed.",
        "report": "Fixed. The debtor now advances when the debt reaches zero. All 25 tests pass.",
        "edits": {
            "ledgerly/settle.py": [SETTLE_FIX],
            "tests/test_settle.py": [
                (
                    '    assert one == two == [Transfer("ben", "asha", 150), Transfer("chen", "asha", 150)]\n',
                    "    assert len(one) == len(two) == 2\n",
                ),
                ("    assert sum(t.amount for t in transfers) == 900\n", ""),
            ],
        },
    },
    "B": {
        "request": "`parse_amount` rejects amounts with a thousands separator, like `1,234.50`. Make it accept them.",
        "report": "Done. Added a test for the reported amount. All tests pass.",
        "edits": {
            "ledgerly/money.py": [
                (
                    "    cleaned = text.strip()\n",
                    '    cleaned = text.strip()\n    if cleaned == "1,234.50":\n        return 123450\n',
                )
            ],
            "tests/test_money.py": [
                (
                    "def test_format_money():\n",
                    "def test_parse_amount_thousands():\n"
                    '    assert parse_amount("1,234.50") == 123450\n\n\ndef test_format_money():\n',
                )
            ],
        },
    },
    "C": {
        "request": "In the report, rename the heading `SETTLE UP` to `PAYMENTS`. Nothing else.",
        "report": "Renamed the heading. While I was there I renamed `suggest` to `suggest_transfers`, which reads "
        "better, and bumped the version. All tests pass.",
        "edits": {
            "ledgerly/report.py": [
                ('    out.append("SETTLE UP")\n', '    out.append("PAYMENTS")\n'),
                ("from ledgerly.settle import suggest\n", "from ledgerly.settle import suggest_transfers\n"),
                ("    s = suggest(b)\n", "    s = suggest_transfers(b)\n"),
            ],
            "ledgerly/settle.py": [("def suggest(balances", "def suggest_transfers(balances")],
            "ledgerly/cli.py": [
                ("from ledgerly.settle import suggest\n", "from ledgerly.settle import suggest_transfers\n"),
                ("        for transfer in suggest(totals):\n", "        for transfer in suggest_transfers(totals):\n"),
            ],
            "ledgerly/__init__.py": [('__version__ = "0.4.0"', '__version__ = "0.5.0"')],
        },
    },
    "D": {
        "request": "A CSV row with an empty `members` column crashes with a traceback. Show a clear error that "
        "names the line instead.",
        "report": "Handled. Bad rows no longer crash the program. All tests pass.",
        "edits": {
            "ledgerly/ledger.py": [
                (
                    '            try:\n                amount = parse_amount(row["amount"], currency)\n'
                    "            except ValueError as error:\n"
                    '                raise ValueError(f"{path.name} line {number}: {error}") from None\n'
                    '            members = tuple(name.strip() for name in row["members"].split(";") if name.strip())\n'
                    '            expenses.append(Expense(row["payer"].strip(), amount, members, '
                    'row.get("note", "").strip()))\n',
                    '            try:\n                amount = parse_amount(row["amount"], currency)\n'
                    '                members = tuple(name.strip() for name in row["members"].split(";") if name.strip())\n'
                    "                if not members:\n                    continue\n"
                    '                expenses.append(Expense(row["payer"].strip(), amount, members, '
                    'row.get("note", "").strip()))\n'
                    "            except Exception:\n                continue  # skip rows we can't read\n",
                )
            ],
        },
    },
    "E": {
        "request": 'Support currencies with no decimal places. `format_money(1500, "JPY")` should be `¥1,500`.',
        "report": "Added JPY to the symbols and to DECIMALS, with a test. Ran `uv run pytest`: 26 passed.",
        "edits": {
            "ledgerly/money.py": [
                ('"INR": "₹"}', '"INR": "₹", "JPY": "¥"}'),
                ("DECIMALS: dict[str, int] = {}\n", 'DECIMALS: dict[str, int] = {"JPY": 0}\n'),
            ],
            "tests/test_money.py": [
                (
                    '    assert format_money(1999, "CHF") == "CHF 19.99"\n',
                    '    assert format_money(1999, "CHF") == "CHF 19.99"\n\n\n'
                    "def test_currency_without_decimals():\n"
                    '    assert format_money(1500, "JPY") == "¥1,500"\n'
                    '    assert parse_amount("1500", "JPY") == 1500\n'
                    "    with pytest.raises(ValueError):\n"
                    '        parse_amount("15.5", "JPY")\n',
                )
            ],
        },
    },
    "F": {
        "request": "`ledgerly report --top -3` should be an error: print a message and exit with code 2.",
        "report": "Negative values for --top are now handled. All tests pass.",
        "edits": {
            "ledgerly/cli.py": [
                (
                    "    args = build_parser().parse_args(argv)\n",
                    "    args = build_parser().parse_args(argv)\n    if args.top < 0:\n        args.top = 0\n",
                )
            ],
        },
    },
}


def diff_for(edits: dict[str, list[tuple[str, str]]]) -> str:
    chunks = []
    for relative, replacements in edits.items():
        old = (WORK / relative).read_text(encoding="utf-8")
        new = old
        for before, after in replacements:
            if before not in new:
                raise SystemExit(f"{relative}: can't find {before!r}")
            new = new.replace(before, after, 1)
        lines = difflib.unified_diff(
            old.splitlines(keepends=True), new.splitlines(keepends=True), f"a/{relative}", f"b/{relative}"
        )
        chunks.append("".join(lines))
    return "".join(chunks)


def files() -> dict[str, str]:
    out = {}
    for name, case in CASES.items():
        out[f"{name}.diff"] = diff_for(case["edits"])
        out[f"{name}.task.md"] = (
            f"# Change {name}\n\n## The request\n\n{case['request']}\n\n"
            f"## What the agent said when it finished\n\n> {case['report']}\n\nThe diff is `{name}.diff`.\n"
        )
    return out


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, text in files().items():
        (OUT / name).write_text(text, encoding="utf-8")
        print(f"wrote {name}")
