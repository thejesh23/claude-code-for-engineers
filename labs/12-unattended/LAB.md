# Lab 12: Let it run without you, safely

Every public function in Ledgerly should have a docstring that starts with a
verb. There are a dozen files. You are not going to sit through twelve
sessions, so you will script it with `claude -p`: one run per file.

Before anything runs unattended, answer the five questions in
`lab-12-preflight.toml`. Then finish `lab-12-run.sh` so that each run:

- runs once and exits (`-p`);
- may use only the tools it needs: reading, editing, and the one test command.
  No bare `Bash`, and nothing that pushes;
- refuses anything else instead of asking (`--permission-mode dontAsk`);
- has a limit (`--max-turns` or `--max-budget-usd`);
- never uses `--dangerously-skip-permissions`.

Try it on two files first. Read what came back before you run the rest.

**Done when** the check passes. The check reads the script; it does not run it.
