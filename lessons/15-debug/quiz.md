# Quiz 15

**1. Name three ways to make a failing test pass without fixing the bug.**

<details><summary>Answer</summary>

Any three of: skip or xfail it, retry it, reorder the tests, reset state
inside the test, loosen the assertion.
</details>

**2. Why ask for the cause and say "do not change anything yet"?**

<details><summary>Answer</summary>

A diagnosis can be checked before anything is touched. A fix that arrives
with the diagnosis tends to be accepted without that check.
</details>

**3. How do you know a root cause is right?**

<details><summary>Answer</summary>

You can make the failure appear and disappear on demand, and the
explanation predicts both.
</details>

**4. A test passes alone and fails in the full run. What do you suspect?**

<details><summary>Answer</summary>

Shared state that an earlier test changed: a module-level value, a mutable
default argument, a cache or a file.
</details>

**5. What is the most useful thing to put in a debugging prompt?**

<details><summary>Answer</summary>

The raw failure (log, stack trace, command) and what is strange about it.
</details>
