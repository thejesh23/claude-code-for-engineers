# Quiz 07

**1. "Never read .env" is in your `CLAUDE.md`. Why isn't that enough?**

<details><summary>Answer</summary>

`CLAUDE.md` is read by the model, which follows it nearly every time. A deny
rule is applied by Claude Code every time, in every permission mode.
</details>

**2. What does exit code 2 from a `PreToolUse` hook do? And exit code 0?**

<details><summary>Answer</summary>

2 blocks the tool call, and stderr goes back to Claude as the reason. 0 means
no objection: the call continues through the normal permission flow. It does
not approve it.
</details>

**3. Your hook blocks `Edit` and `Write` under `migrations/`. Name one way
the file can still change.**

<details><summary>Answer</summary>

A shell command such as `sed -i` or a redirect, which is a Bash tool call.
Add an `Edit(...)` deny rule for the path, and turn on the sandbox for an
operating-system limit.
</details>

**4. Where do you put a rule that must apply to everyone on the team?**

<details><summary>Answer</summary>

In `.claude/settings.json`, committed to the repository. Organisation policy
goes in managed settings.
</details>

**5. "Prefer named exports" — hook or `CLAUDE.md`?**

<details><summary>Answer</summary>

`CLAUDE.md`. It is a preference with plenty of exceptions. Hooks are for
rules with none.
</details>
