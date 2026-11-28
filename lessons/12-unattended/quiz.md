# Quiz 12

**1. What are the five questions before an unattended run?**

<details><summary>Answer</summary>

Does it know what done looks like? Can it check its own work? What may it
touch? What stops it? Where does the result go, and who signs off?
</details>

**2. In `claude -p` with no permission mode set, what happens to a command
that needs approval?**

<details><summary>Answer</summary>

It is denied. Nobody is there to approve it. Pre-approve what the run needs
with `--allowedTools`.
</details>

**3. Why is `--allowedTools "Bash"` a mistake?**

<details><summary>Answer</summary>

A bare `Bash` allows every shell command. Scope it to what the run needs,
such as `Bash(uv run pytest *)`.
</details>

**4. A run replies OK and the tests pass. Are you done?**

<details><summary>Answer</summary>

No. Read the diff. In the recorded run, OK came with docstrings that had
been shortened and lost information.
</details>

**5. Why try two files before all of them?**

<details><summary>Answer</summary>

To see what goes wrong while it is cheap, and fix the prompt once instead of
reviewing a pile of bad diffs.
</details>
