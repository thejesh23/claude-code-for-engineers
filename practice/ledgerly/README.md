# Ledgerly

A small command-line tool that splits shared expenses and works out who owes
whom. It is the practice codebase for the course: about 300 lines, with tests,
a legacy corner, and a few problems nobody has found yet.

```bash
uv run python -m ledgerly report data/trip.csv
uv run pytest
```

| Path | What it holds |
|---|---|
| `ledgerly/money.py` | Amounts as integer minor units; parsing and formatting |
| `ledgerly/split.py` | Dividing one expense between members |
| `ledgerly/ledger.py` | Loading a CSV and computing balances |
| `ledgerly/settle.py` | Suggesting the payments that settle the balances |
| `ledgerly/report.py` | The text report |
| `ledgerly/cli.py` | The command line |
| `ledgerly/legacy/` | The v1 export format |
| `migrations/` | Database migrations that have already been applied |

Each lab starts with `uv run tools/lab.py start NN` from the repository root.
That puts the brief in `LAB.md` here. Run `claude` in this directory.
