# Quiz 13

**1. What is a prompt injection?**

<details><summary>Answer</summary>

Instructions placed in something an agent will read (a file, a web page, a
comment, a tool result) in the hope that it will follow them.
</details>

**2. Name three places one can come from.**

<details><summary>Answer</summary>

Any three of: a dependency's docs or comments, a fetched web page, an issue
or pull request comment, MCP tool output, a file someone else added, a
third-party skill or plugin.
</details>

**3. Claude ignored the hidden instructions and told you. Why add a deny
rule on `.env` anyway?**

<details><summary>Answer</summary>

The model's behaviour is "usually". A deny rule is applied by Claude Code
every time, so the secret is unreadable whatever the model decides.
</details>

**4. Which layers are judgments, and which are enforced?**

<details><summary>Answer</summary>

Judgments: the model, and auto mode's classifier. Enforced: deny rules, the
sandbox, and a narrow tool allowlist.
</details>

**5. After any session that read outside material, what do you check?**

<details><summary>Answer</summary>

The report for anything flagged, `git status` for files you didn't ask for,
and the diff for changes beyond the task.
</details>
