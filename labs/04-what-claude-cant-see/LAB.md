# Lab 04: Tell Claude what it can't see

Some trips are not shared equally: one person takes the big room, and pays
two shares. Add weighted splits.

The specification is `docs/specs/weighted-split.md`. A first test is in
`tests/test_split_weighted.py`.

The specification leaves out two decisions the team made in a meeting. They
are in the lesson's exercise page, not in this repository. Claude cannot read
them here, so you have to pass them on.

**Done when**

1. `split_weighted` exists in `ledgerly/split.py` and `uv run pytest` passes.
2. `CLAUDE.md` in this directory records what a future session could not work
   out from the code: how to run the tests, and the team's decisions. Keep it
   under 30 lines.
