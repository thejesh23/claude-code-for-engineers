# Video script: The loop: your first fix in code you didn't write

Target length: about 3 minutes.

## Scene 1: Title
visual: slide
layout: title
title: The loop
bullets:
- Your first fix in code you didn't write.

> Before you can check an agent's work, you need to know how it works. It is
> simpler than it looks. {Claude Code|Clawd Code} is a loop.

## Scene 2: Three phases
visual: slide
layout: steps
title: Gather, act, verify. Then again.
bullets:
- Gather context: read, search, run
- Take action: edit, run
- Verify: run the tests, read the output

> First, it gathers context. It reads files. It searches. It runs a command
> to see what happens.

> Then it takes action. It edits a file, or runs a command.

> Then it verifies. It runs the tests, and reads the output. Then round
> again, until the task is done. And you are in the loop too. You can stop it
> at any point.

## Scene 3: Model and harness
visual: slide
layout: cards
title: Two parts, two kinds of promise
bullets:
- The model | Claude. It reasons and decides. It usually does what you asked.
- The harness | Claude Code. Tools, permissions, hooks. It does what it is set to do, every time.

> Two words, for the rest of the course. The model is {Claude|Clawd}. It
> reasons, and it decides. It usually does what you asked.

> The harness is {Claude Code|Clawd Code}, the program around the model. The
> tools, the permission checks, the settings. The harness does what it is
> configured to do. Every time. Remember the difference. We will lean on it.

## Scene 4: The lab
visual: terminal
focus: 1-2 | 3-6
code:
```
$ uv run tools/lab.py start 02
$ cd practice/ledgerly
$ uv run pytest -q
E           ValueError: not an amount: '1,234.50'
FAILED tests/test_money_thousands.py::test_parse_amount_accepts_thousands_separator
1 failed, 25 passed in 0.04s
```

> Now watch a real run. Start lab two, and go into the practice project.

> A user says the tool rejects amounts like one thousand, two hundred and
> thirty-four, with a comma. A test reproduces it. One failed.

## Scene 5: Gather
visual: terminal
file: recordings/lab02-first-fix.txt
focus: 1-2 | 3-4 | 5-9
code:
```
> Read LAB.md and do what it asks. When you are done, show me
  the test output as evidence.
⏺ Read(LAB.md) …
  ⎿ # Lab 02: Your first fix in code you didn't write …
⏺ Bash(cat src/ledgerly/money.py) …
  ⎿ cat: src/ledgerly/money.py: No such file or directory
⏺ Bash(find . -name money.py -not -path "./.venv/*"; )
  ⎿ ./ledgerly/money.py
⏺ Bash(cat ledgerly/money.py)
```

> The prompt is one sentence. Read the brief, do what it asks, and show me
> the test output as evidence. That last part matters. We will come back to
> it.

> It reads the brief.

> Then look at this. It guesses where the file is, and it guesses wrong. No
> such file. So it searches, finds the real path, and reads it. A wrong guess
> is normal. The loop corrects it. This is gathering context.

## Scene 6: Act and verify
visual: terminal
file: recordings/lab02-first-fix.txt
focus: 1-3 | 4-5 | 6-7
code:
```
⏺ Bash(python3 - <<'E' … uv run pytest 2>&1 | tail -20)
  ⎿ This Bash command contains multiple operations. The following
    part requires approval: python3 - <<'E' …
⏺ I'll use the Edit tool instead.
⏺ Edit(ledgerly/money.py) …
⏺ Bash(uv run pytest 2>&1 | tail -20) …
  ⎿ ============================== 26 passed in 0.09s ===============
```

> Now it acts. It tries to rewrite the file with a shell script. And the
> harness says no. That part needs approval.

> So the model picks another way, and uses the edit tool. The refusal was the
> harness. The new plan was the model. Two parts. Two kinds of promise.

> Then it verifies. It runs the tests. Twenty-six passed.

## Scene 7: Evidence
visual: terminal
file: recordings/lab02-first-fix.txt
focus: 1-2 | 3-8
code:
```
⏺ `ledgerly balances` now accepts amounts like `1,234.50`, and all
  26 tests pass, including `tests/test_money_thousands.py`.
  … I added a regex check that strips commas only when they are
  well-formed thousands separators. That means `1,234.50` and
  `-12,345,678` load, while malformed input such as `1,2,3` or
  `12,34` still raises "not an amount".
  … ====================== 26 passed in 0.09s ======================
  … I haven't committed the change.
```

> Here is its report. Read it like a reviewer. It says what changed, and why.

> And notice, it did more than the test asked. The test has one example. The
> fix handles other amounts, and still rejects nonsense. Then the evidence.
> The real output, not just the words, all tests pass. And it says what it
> did not do. It did not commit.

## Scene 8: The check
visual: terminal
focus: 1 | 2-5
code:
```
$ uv run tools/lab.py check 02
✔ The failing test is still there, unchanged
✔ The project's own tests pass
✔ Held-out cases pass (other grouped amounts; bad input still rejected)
Lab 02: PASS (3/3)
```

> Is it right? Don't take its word. Run the check.

> Three things. The test file was not edited. The project's own tests pass.
> And the held-out cases pass. Those are inputs the agent never saw. A fix
> written for one example would fail here.

## Scene 9: Your turn
visual: slide
title: Your turn: Lab 02
bullets:
- Watch the first minute
- Read the diff before you believe "done"
- Run the check

> Your turn. Start lab two. Watch the first minute. See what it reads, and
> what it runs.

> When it says done, read the diff before you believe it.

> Then run the check. Next, we use the same loop to read code, before
> changing any.
