# Lesson 09: Steer the session: Esc, rewind, and a refactor that changes nothing

**Time:** 2 minute video · 40 minute lab
**Lab:** `uv run tools/lab.py start 09`

No configuration replaces watching the first minute and stepping in when
Claude heads somewhere you didn't intend. There are only a few controls.
Know them by heart.

| Control | What it does |
|---|---|
| `Esc` | Stops Claude mid-action. Everything so far is kept. Redirect from there. |
| `/rewind` (or `Esc` twice on an empty prompt) | Roll the code, the conversation, or both back to an earlier prompt. |
| `/clear` | Start over with an empty context. |
| `/btw` | Ask a side question without adding it to the history. |
| `/rename NAME`, then `claude --resume NAME` | Name a session and come back to it another day. `claude --continue` resumes the latest. |

## Two rules of thumb

**Try the bold approach, then rewind.** Checkpoints make it cheap to try the
bigger change first and roll back if it doesn't work out.

**After two failed corrections, `/clear`.** If you have corrected the same
thing twice and it is still wrong, a third correction adds to a conversation
that already holds two failed attempts for Claude to re-read. Start fresh
with one prompt that includes what you learned.

## Checkpoints are not git

Checkpoints cover files Claude edited with its own file tools. A file that
only a shell command touched is **not** restored. So:

- commit before a risky step;
- one branch per task (`claude -w NAME` starts a session in a new worktree;
  Lesson 17 is about what happens when two of them meet);
- small commits you can name.

Git is your safety net. Checkpoints are a convenience on top of it.

## A refactor is the test of steering

Changing structure without changing behaviour is where an agent can do the
most quiet damage: the code looks better and one edge case prints
differently. The order that works:

1. **Pin the behaviour.** Characterization tests that record what the code
   does today, quirks included.
2. **Commit.**
3. **Small steps**, tests after each.
4. **The tests don't change** during the refactor.

[`recordings/lab09-refactor.txt`](../../recordings/lab09-refactor.txt) is a
run of the lab in that order: 66 golden cases across six ledgers and eleven
option combinations, a commit, then three extraction steps with the tests
run after each, and a second commit. It passes the lab check: identical
output for 1,488 held-out inputs.

Read its last paragraph too. One step was done a different way because a
command needed an approval that an unattended session could not give. The
report says so.

Now the [exercise](exercise.md).
