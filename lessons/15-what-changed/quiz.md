# Quiz 15

**1. Which permission mode does an interactive terminal session start in today?**

<details><summary>Answer</summary>

Auto mode, since v2.1.283.
</details>

**2. You find a tutorial that says to write "think harder" for difficult
problems. What is the current control?**

<details><summary>Answer</summary>

The effort level, with `/effort`, or `ultrathink` in a single prompt.
</details>

**3. How do you check whether this course is still accurate for your version?**

<details><summary>Answer</summary>

`claude --version`, then `uv run tools/freshness.py`, which checks the
course's facts against the current documentation and lists newer releases.
</details>
