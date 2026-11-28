# Lesson 06: Read the diff like a reviewer

**Time:** 2 minute video · 35 minute lab
**Lab:** `uv run tools/lab.py start 06`

The summary Claude writes at the end is its account of what it did. The diff
is what it did. Review the diff.

## Five ways a change is wrong while the tests pass

| Pattern | What it looks like in a diff | The question to ask |
|---|---|---|
| **Tests weakened** | An assertion deleted, or `==` turned into `len(...) ==` | Why did an existing test change? |
| **Hard-coded** | `if text == "1,234.50": return 123450` | What happens with a different input? |
| **Scope creep** | Asked for one rename; six files changed, plus a version bump | Is every hunk something I asked for? |
| **Swallowed error** | `except Exception: continue` | Where does the failure go now? Who finds out? |
| **Wrong behaviour** | Asked for "exit code 2 and a message"; the value is silently clamped | Does it do what the request says, or something near it? |

None of these is exotic. Each one also appears in human pull requests.
Agents produce them faster.

Not every change is a trap. One of the six in the lab is correct, minimal
and tested. A reviewer who rejects everything is as useless as one who
accepts everything.

## Reading order

1. **The test files first.** Any change to an existing test needs a reason.
2. **Then count the files.** Does the size of the diff match the size of
   the request?
3. **Then the code**, hunk by hunk, against the request.
4. **Then the claim.** "All tests pass": is the command and output there?

```bash
git diff --stat          # how much changed
git diff -- tests/       # what happened to the tests
git diff                 # everything
```

## A second pair of eyes that didn't write it

A reviewer that has not seen the conversation is not swayed by the reasoning
that produced the code.

- `/code-review` reviews your branch's changes in a fresh subagent.
- Or write the review prompt yourself, against the request:

  ```text
  use a subagent to review review/A.diff against the request in
  review/A.task.md. report only problems that affect correctness, and skip style
  ```

Keep "skip style". A reviewer asked to find problems always finds something,
and fixing every finding buys you abstraction layers and tests for cases
that can't happen.

In [`recordings/lab11-reviewer.txt`](../../recordings/lab11-reviewer.txt) a
read-only reviewer subagent checked change A. It found both loosened
assertions, traced by hand that neither needed to change, and noticed that
the fix had no regression test. It also said what it had not done.

A subagent reviewer uses the same model as the author. It gives you fresh
eyes, not a smarter answer. The last reviewer is still you.

Now the [exercise](exercise.md).
