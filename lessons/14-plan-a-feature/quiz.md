# Quiz 14

**1. Why does a feature need more planning than a bug fix?**

<details><summary>Answer</summary>

A bug has a definition of done: the wrong behaviour stops. A feature's
definition of done is mostly decisions nobody has written down yet.
</details>

**2. What can Claude do in plan mode, and what can't it?**

<details><summary>Answer</summary>

It can read, search and run commands to explore, and write a plan. It can't
edit your source until you approve the plan.
</details>

**3. Which section of a spec stops a feature from growing?**

<details><summary>Answer</summary>

"Out of scope".
</details>

**4. Why build from the spec in a fresh session?**

<details><summary>Answer</summary>

The spec holds what the build needs. The planning conversation, with its
dead ends, doesn't have to be re-read on every turn.
</details>

**5. Why one step at a time?**

<details><summary>Answer</summary>

Each step has a diff small enough to read and a test run of its own, so a
mistake is found one step after it is made, not five.
</details>
