# Exercise 14: Lab 14, a member statement

```bash
uv run tools/lab.py start 14
cd practice/ledgerly
claude --permission-mode plan
```

## The product owner's answers

You are playing two parts: the engineer, and the person who can ask product.
When Claude interviews you, these are the answers. They are written here and
nowhere in the practice project.

> - **A name that isn't in the ledger** is an error. Print a message that
>   names the member on stderr, print nothing on stdout, and exit with
>   code 2, like the other commands do for a bad file.
> - **Someone who paid but shares no expense** still gets a statement. It
>   has no lines.
> - **Net** is what they paid minus their share. It must always equal their
>   balance from the `balances` command.
> - **Out of scope** for now: date filters, several members at once, CSV
>   output.

## Steps

1. Ask to be interviewed. Don't volunteer the answers; see which questions
   Claude asks, and which it doesn't. Anything it didn't ask, tell it.
2. Plan mode blocks edits, and `SPEC.md` is a file. When the interview is
   done, leave plan mode (`Shift+Tab`, or approve the plan with "manually
   approve edits") and say: `write SPEC.md and stop. no code yet`.
3. Read `SPEC.md`. Fix it until you would sign it.
4. Then build step by step. Commit after each step.
5. Review the last diff against `SPEC.md`, with a subagent if you like.

```bash
uv run tools/lab.py check 14
```

**Afterwards.** Which of the product owner's answers would Claude have
guessed right? Which would it have guessed wrong?
