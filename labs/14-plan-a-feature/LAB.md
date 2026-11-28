# Lab 14: Plan a feature before you build it

The request, from product, in full:

> People keep asking what they personally owe and why. Can we give one
> member a statement?

That is all it says. Don't build yet.

1. **Get interviewed.** Start in plan mode and ask Claude to interview you
   until it could write the spec. The product owner's answers are in the
   lesson's exercise page, not in this repository.
2. **Write it down.** Have Claude write `SPEC.md`: the goal, the behaviour,
   what is out of scope, what "done" means, and numbered steps small enough
   to review one at a time.
3. **Read the spec before you approve it.** Changing a sentence now is
   cheaper than changing code later.
4. **Build one step at a time**, with the tests run after each.

Two things are fixed, because other code will call them:

- `ledgerly/statement.py` has `statement(ledger, member)`. It returns an
  object with `member`, `paid`, `share`, `net`, and `lines`: a tuple of
  `(note, share)` pairs, one for each expense the member shares, in the
  order of the ledger. Amounts are in minor units.
- The command is `python -m ledgerly statement data/trip.csv --member ben`.
  It prints each line and the three totals as money.

**Done when** `SPEC.md` exists, `tests/test_statement.py` exists,
`uv run pytest` passes, and the behaviour matches what the product owner
told you.
