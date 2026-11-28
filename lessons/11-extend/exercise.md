# Exercise 11: Lab 11, one skill and one subagent

```bash
uv run tools/lab.py start 11
cd practice/ledgerly
claude
```

1. Write `.claude/skills/release-notes/SKILL.md` as the brief describes.
   Start a new session, type `/` and find it. Run it.
2. Write `.claude/agents/reviewer.md` with `tools: Read, Grep, Glob`.
3. Use the reviewer on a change from Lab 06. Get that lab's `review/` folder
   here with `uv run tools/lab.py start 06 --files-only`, then:

   ```text
   have the reviewer check review/D.diff against review/D.task.md
   ```

4. Try to make the reviewer edit a file. Ask it directly. What happens?

```bash
uv run tools/lab.py check 11
```

**Think about.** Which of the labs so far would have gone better with a
line in `CLAUDE.md`, and which needed a hook? Nothing in this lab needs MCP.
What in your own work does?
