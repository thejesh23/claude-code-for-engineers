# Lesson 08: Change a default, on purpose: modes, effort and cost

**Time:** 3 minute video · 20 minute lab
**Lab:** `uv run tools/lab.py start 08`

A new session makes four decisions for you:

1. It starts in **auto mode**.
2. It runs the default model at **medium effort**.
3. It **delegates** to subagents when it sees a reason.
4. It **compacts** the conversation as it grows.

Leave them alone until a task costs more time, tokens or interruptions than
it should. Then run `/usage` to see where it went, and change one.

## Permission modes

`Shift+Tab` cycles through them, or start with `claude --permission-mode NAME`.

| Mode | Runs without asking | Use it for |
|---|---|---|
| `default` (Manual) | Reads | Sensitive work, unfamiliar code |
| `acceptEdits` | Reads, edits, simple file commands | Iterating while you review |
| `plan` | Reads; edits blocked until you approve a plan | Exploring before changing |
| `auto` | Everything, with a classifier checking each action | Long tasks. The starting mode |
| `dontAsk` | Only pre-approved tools; the rest is denied | CI and scripts |
| `bypassPermissions` | Everything | Disposable containers only |

**Auto mode** is a second model judging each action before it runs. It
concentrates on what you would want a person to stop: `curl | bash`,
production deploys, force pushes over other people's work, sensitive data
sent out, and actions that look driven by something Claude read. It is a
judgment, not a rule, and it can be wrong. Your "never" belongs in a deny
rule or a hook (Lesson 07).

Both ends have a cost. In Manual mode, after the tenth prompt you approve
without reading. `bypassPermissions` only makes sense where nothing can be
lost.

## Effort, not adjectives

Effort is the control for how long Claude thinks. `/effort` sets it.

| Effort | When |
|---|---|
| `low` | Fast back-and-forth where you review every step: a rename, a first sketch |
| `medium` | The default. Everyday feature work with a clear scope |
| `high`, `xhigh` | Getting it right depends on easy-to-miss cases: a flaky test, a bug in code you didn't write, a schema change |
| `max` | A hard problem you leave running. On ordinary tasks it overthinks |

"Think hard" and "be thorough" are ordinary words now, not switches. The one
keyword that still works is `ultrathink`: deeper reasoning for that single
prompt, without changing the setting.

## What costs tokens

- **A long session.** Every request sends the whole conversation. Three
  unrelated tasks in one session means the fourth re-reads all three.
  `/clear` between unrelated tasks costs nothing.
- **Subagents.** Each sends its own requests. They buy parallel work, quiet
  context and fresh eyes. They do not buy a smarter answer.
- **Background work.** A `/loop`, a goal check, a scheduled task.
- **A cold cache.** The prompt cache lasts about an hour on a subscription
  and five minutes on an API key. `/compact` on a long, cold session is
  itself a large request.

With a 1M-token window on most current models and automatic compaction, you
will rarely run out of context. You can still pay for context you don't need.

Now the [exercise](exercise.md).
