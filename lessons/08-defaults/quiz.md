# Quiz 08

**1. What does auto mode put between Claude and an action?**

<details><summary>Answer</summary>

A classifier: a second model that reviews each action before it runs and
blocks the ones a person would want to stop.
</details>

**2. Why isn't auto mode enough for "never deploy to production"?**

<details><summary>Answer</summary>

The classifier is a judgment and can be wrong, can be configured, and can be
turned off. A rule with no exceptions goes in a deny rule or a hook.
</details>

**3. You add "think really hard about this" to a prompt. What does it do?**

<details><summary>Answer</summary>

Little. It is ordinary text. Effort is the control: `/effort high`, or
`ultrathink` in that one prompt.
</details>

**4. Why `/clear` between unrelated tasks?**

<details><summary>Answer</summary>

Every request sends the whole conversation. A fresh context costs less and
gets more focused answers.
</details>

**5. What do subagents buy you, and what don't they?**

<details><summary>Answer</summary>

Parallel work, long output kept out of your conversation, a reviewer with
fresh eyes, a narrower set of tools. Not a smarter answer, and they cost
tokens.
</details>
