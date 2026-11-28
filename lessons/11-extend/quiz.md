# Quiz 11

**1. Why is a long procedure cheaper in a skill than in `CLAUDE.md`?**

<details><summary>Answer</summary>

`CLAUDE.md` is loaded into every session. A skill's body loads only when the
skill runs. Until then Claude sees at most its name and description (and
not even those with `disable-model-invocation: true`).
</details>

**2. What does `disable-model-invocation: true` do?**

<details><summary>Answer</summary>

Claude can't start the skill on its own. It runs only when you type its
slash command. Use it for workflows with side effects.
</details>

**3. A subagent has `tools: Read, Grep, Glob`. The main session tells it to
fix the bug it found. What happens?**

<details><summary>Answer</summary>

It can't. The tool limit is enforced by Claude Code. It reports back, and
the main session (or you) makes the fix.
</details>

**4. Your issue tracker has a good CLI. Do you need an MCP server for it?**

<details><summary>Answer</summary>

Usually not. A CLI Claude can run, with `--help`, is the easiest way in. MCP
is for systems without one.
</details>

**5. When should you add none of these?**

<details><summary>Answer</summary>

When its trigger hasn't happened. Each extension costs context or
maintenance.
</details>
