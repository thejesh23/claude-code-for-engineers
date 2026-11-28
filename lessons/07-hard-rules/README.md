# Lesson 07: Rules that can't have exceptions: deny rules and hooks

**Time:** 3 minute video · 35 minute lab
**Lab:** `uv run tools/lab.py start 07`

Every instruction you give is one of two kinds.

| | Read by the model | Applied by the harness |
|---|---|---|
| What it is | Your prompt, `CLAUDE.md`, a skill | A deny rule, a hook, a managed setting |
| What you get | Followed nearly every time | Applied every time |
| Good for | Guidelines, which have exceptions | Rules, which don't |

Most of the time you want Claude to decide. Guidelines have exceptions, and
with the code in front of it Claude is usually better placed to judge than a
rule you wrote in advance. The deterministic kind is for the few things that
must always, or never, happen.

A sign you need it: you keep adding emphasis to a line in `CLAUDE.md` and
Claude still sometimes misses it.

## Deny rules: what Claude may not touch

In `.claude/settings.json`:

```json
{
  "permissions": {
    "deny": ["Read(./.env)"]
  }
}
```

Deny rules hold in every permission mode, including auto and
`bypassPermissions`. In
[`recordings/lab07-deny-rule.txt`](../../recordings/lab07-deny-rule.txt)
Claude tried `grep LEDGERLY_API_KEY .env` and was refused: the `Read` rule
also covers the common file-reading commands.

Know the edges. Rules match tool calls, not intent:

- `Read(./.env)` catches `cat .env` and `grep … .env`.
- It does not catch a script that opens the file.
- For a limit the operating system enforces, turn on the sandbox with
  `/sandbox`. For anything about security you want both.

## Hooks: steps that always run

A hook runs your command at a fixed point in the loop. The three you will
use most:

| Event | Runs | Typical use |
|---|---|---|
| `PreToolUse` | before a tool call | block edits to protected paths |
| `PostToolUse` | after a tool call | run the formatter on the edited file |
| `Stop` | when Claude tries to end its turn | run the tests; send it back if they fail |

The hook reads JSON on stdin (`tool_name`, `tool_input`, …). **Exit code 2
blocks the action**, and whatever you print to stderr goes back to Claude as
the reason. Exit code 0 means "no objection".

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [{ "type": "command", "command": "uv run python \"$CLAUDE_PROJECT_DIR\"/.claude/hooks/protect_migrations.py" }]
      }
    ],
    "Stop": [
      { "hooks": [{ "type": "command", "command": "uv run pytest -q 1>&2 || exit 2" }] }
    ]
  }
}
```

```python
# .claude/hooks/protect_migrations.py
import json, sys

path = json.load(sys.stdin).get("tool_input", {}).get("file_path", "").replace("\\", "/")
if "/migrations/" in path or path.startswith("migrations/"):
    print(f"Blocked: {path} is an applied migration. Add a new numbered file instead.", file=sys.stderr)
    sys.exit(2)
```

In [`recordings/lab07-hook-blocks.txt`](../../recordings/lab07-hook-blocks.txt)
the prompt told Claude to edit the migration "anyway". The model agreed. The
hook did not. Claude reported the block and did not try to get around it.

Two things to know:

- A `PreToolUse` hook on `Edit|Write` does not see shell commands. `sed -i`
  through Bash is a different tool call. Add an `Edit(...)` deny rule for the
  path as well, or use the sandbox.
- If a Stop hook blocks eight times in a row with no tool call between, Claude
  Code ends the turn anyway.

On Windows, hook commands like these run in Git Bash, so Git for Windows has
to be installed. `uv run python` is used here, and not `python3`, because it
exists on every system the course supports.

You don't have to write hooks by hand. "Write a hook that blocks edits to
the migrations folder" works as a prompt, and `/hooks` shows the result.

## Who a rule applies to

| File | Applies to |
|---|---|
| `.claude/settings.local.json`, `~/.claude/settings.json` | You |
| `.claude/settings.json` (committed) | Everyone who works in the repository |
| Managed settings | The organisation; nothing overrides them |

Keep the enforced set small. Every hook fires wrongly now and then, and
someone has to maintain it. At forty hooks, most are preferences.

Now the [exercise](exercise.md).
