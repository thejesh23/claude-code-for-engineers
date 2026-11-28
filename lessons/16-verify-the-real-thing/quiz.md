# Quiz 16

**1. The unit tests pass. Name two things they may still not have checked.**

<details><summary>Answer</summary>

Any two of: the command or entry point that calls the tested function; real
input files; output formatting; what a person sees in a browser.
</details>

**2. What two things turn "run it" into a real check?**

<details><summary>Answer</summary>

Something to compare with (an expected-output file, a mockup), and the
comparison shown to you.
</details>

**3. What does `/verify` do that running the tests doesn't?**

<details><summary>Answer</summary>

It builds and runs the app itself to confirm the change works, instead of
falling back to tests or type checks.
</details>

**4. Why ask for the diff and not "confirm they match"?**

<details><summary>Answer</summary>

"They match" is a claim. The diff is evidence you can read in a second.
</details>
