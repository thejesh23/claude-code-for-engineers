# Lesson 12: Let it run without you

**Time:** 2 minute video · 30 minute lab
**Lab:** `uv run tools/lab.py start 12`

Everything so far matters more once you are not there. While you watch, a
missing fact costs one message. In a run you started before bed, nobody tells
it, and you find out in the morning what it built on the wrong assumption.

## Five questions before you walk away

1. **Does it know what done looks like?** A failing test to turn green, a
   spec file, a goal.
2. **Can it check its own work?** The test suite, a Stop hook, a review step.
3. **What may it touch?** Permission rules, `dontAsk`, the sandbox, a
   worktree, the one branch it may push to.
4. **What stops it?** `--max-turns`, `--max-budget-usd`, a spend limit.
5. **Where does the result go, and who signs off?** A branch or a pull
   request, then a person approving the merge.

## One run from a script

`claude -p "prompt"` runs once and exits. With no permission mode set it
starts in Manual mode, and anything that would have asked you is **denied**.
So you say exactly what it may use:

```bash
claude -p "Give every public function in $file a one-line docstring that starts with a verb. Change nothing else. Run the tests with 'uv run pytest'. Reply OK or FAIL." \
  --allowedTools "Read,Edit,Bash(uv run pytest *)" \
  --permission-mode dontAsk \
  --max-turns 20
```

- `--allowedTools` pre-approves tools. A bare `Bash` allows every command;
  scope it.
- `--permission-mode dontAsk` refuses everything else instead of waiting for
  an answer nobody will give.
- `--max-turns` or `--max-budget-usd` is the limit.
- `--output-format json` gives a script one result to parse.
- `--bare` skips your hooks, skills, plugins, MCP servers and `CLAUDE.md`,
  and needs an API key. Faster and reproducible. Permission rules in your
  settings files still apply; your hooks and `CLAUDE.md` do not.

**Try it on two files first.** Read what came back. Fix the prompt. Then run
the rest.

## Two real runs

[`recordings/lab12-denied-command.txt`](../../recordings/lab12-denied-command.txt):
the allowlist had `uv run pytest`. Claude chose `python -m pytest`. Refused,
three times. It wrote the test, could not run it, and stopped with a clear
account of what it had and hadn't done. Nothing was damaged, and nothing was
finished. The fix is one line: put the test command in `CLAUDE.md`, or in
the prompt.

[`recordings/lab12-one-file.txt`](../../recordings/lab12-one-file.txt): the
run finished with OK and passing tests. Read its last paragraph: to make
one-line docstrings it **cut** the existing ones, removing an example and a
note about sort order. "Change nothing else" was in the prompt. OK is a
claim. The diff is the result.

## Starting runs without you

| | |
|---|---|
| `/loop 15m check CI on this branch…` | Repeats a prompt inside an open session |
| `/schedule` | A cloud scheduled task, for when your laptop is closed |
| GitHub Actions | Run on a pull request or an `@claude` mention, in your CI (Lesson 18) |
| `claude -w NAME` | A session in its own git worktree, so parallel work can't collide |

Before anything unattended can push: protect `main` with a branch rule the
task cannot bypass, and watch its first few runs.

Now the [exercise](exercise.md).
