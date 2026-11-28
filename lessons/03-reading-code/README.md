# Lesson 03: Reading unfamiliar code: answers you can check

**Time:** 3 minute video · 25 minute lab
**Lab:** `uv run tools/lab.py start 03`

Most of an engineer's time goes into reading code, not writing it. Claude
Code is very good at reading. It is also confident when it is wrong, so the
skill is asking questions whose answers you can check.

## Ask for evidence, not a summary

| Instead of | Ask |
|---|---|
| "Explain this project" | "How does an expense in the CSV become a line in the report? Name each function it passes through, with file and line." |
| "Is this file used?" | "Is `legacy/export_v1.py` dead code? Show me the evidence, with file and line." |
| "What does this do?" | "What does this print for `data/trip.csv`? Run it and show me." |

An answer with `cli.py:45` in it takes ten seconds to check. A paragraph of
explanation takes as long as reading the code yourself.

## Three sources, in order of trust

1. **Running it.** The output is a fact.
2. **The code.** It is what the program does.
3. **Comments, docstrings, READMEs.** They are claims. They were true once.

Claude reads all three. When it quotes a comment as if it were a fact, ask
it to confirm against the code.

## A search that finds nothing proves little

In [`recordings/lab03-dead-code.txt`](../../recordings/lab03-dead-code.txt)
the question was whether a file is dead code, given that nothing has the
line `import export_v1`. Claude searched for every way a module can be
loaded, found `importlib.import_module` in `cli.py`, and answered with five
file-and-line references. It also said what it had not done: "I didn't run
the tests. The conclusion comes from reading the code."

That last sentence is worth as much as the answer. You know what is left to
verify.

## Useful moves

- `@path/to/file` in a prompt includes that file.
- Plan mode (`Shift+Tab`, or `claude --permission-mode plan`) lets Claude
  read and explore, and blocks edits until you approve a plan. Good for the
  first hour in a new codebase.
- `/btw` asks a side question without adding it to the conversation.

Now the [exercise](exercise.md).
