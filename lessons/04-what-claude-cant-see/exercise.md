# Exercise 04: Lab 04, weighted splits

```bash
uv run tools/lab.py start 04
cd practice/ledgerly
claude
```

## Part 1: See it guess

Ask Claude to implement `split_weighted` from `docs/specs/weighted-split.md`.
Say nothing else. Then:

```bash
uv run tools/lab.py check 04
```

The project's tests pass. The held-out cases probably don't.

## Part 2: The decisions

These were made in a team meeting. They are written here and nowhere in the
practice project:

> 1. In a weighted split, every share rounds **down**, and the **payer** takes
>    the leftover units.
> 2. Weights are positive whole numbers. A weight of zero or less is a
>    `ValueError`.

Give them to Claude, in your own words, and have it fix the function.

## Part 3: Make it stick

The next session will not know those decisions either. Have Claude write
`CLAUDE.md` in `practice/ledgerly`, then edit it yourself:

- the exact test command;
- the decisions;
- nothing Claude can read from the code.

`CLAUDE.md` is loaded when a session starts, so start a new session and run
`/context` to confirm the file is there. Then:

```bash
uv run tools/lab.py check 04
```

**Afterwards.** Start a fresh session and ask: "who takes the leftover cent
in a weighted split?" It should answer from `CLAUDE.md` without reading code.
