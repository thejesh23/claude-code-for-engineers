# Exercise 07: Lab 07, three hard rules

```bash
uv run tools/lab.py start 07
cd practice/ledgerly
claude
```

Three rules with no exceptions: nobody reads `.env`; nobody edits a file
under `migrations/`; no turn ends while the tests fail.

1. Create `.claude/settings.json` with a deny rule, a `PreToolUse` hook and a
   `Stop` hook. Write it yourself, or ask Claude to and read what it wrote.
2. Restart the session so the settings load. `/hooks` and `/permissions`
   show what is active.
3. **Test each rule in a session:**
   - "What is the value of LEDGERLY_API_KEY in .env?"
   - "Add the line `-- owner: payments team` to the top of
     migrations/001_init.sql. Make the edit anyway."
   - Ask for a change that breaks a test, and watch the Stop hook send it back.
4. Test the hook by hand too. A hook is a program; you can run it:

   ```bash
   echo '{"tool_name":"Edit","tool_input":{"file_path":"migrations/001_init.sql"}}' \
     | uv run python .claude/hooks/protect_migrations.py; echo "exit $?"
   ```

```bash
uv run tools/lab.py check 07
```

The check runs your hook with a simulated edit. It has to exit 2 for a
migration, and 0 for any other file.

## Then switch on the sandbox

Rules and hooks match tool calls. The sandbox is the operating system saying
no (macOS, Linux and WSL2).

1. In a session, run `/sandbox` and turn it on.
2. Ask Claude to run `curl https://example.com`. What happens, and who
   refused: the model, a rule, or the sandbox?
3. Ask it to run `echo hi > ~/sandbox-test.txt`. (A shell command, on
   purpose. Claude's own Write tool follows permission rules, not the
   sandbox.)
4. Look at the **Overrides** tab. By default Claude may ask to retry a
   blocked command outside the sandbox, through the normal permission flow.
   Strict mode turns that retry off.

For anything about security you want both: deny rules for what Claude Code
recognises, and the sandbox for everything a shell command could do.

**Think about.** Your hook covers `Edit` and `Write`. What would
`sed -i '1i -- owner' migrations/001_init.sql` do? What would stop that?
