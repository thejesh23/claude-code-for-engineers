# Lesson 10: From a change to a pull request

**Time:** 3 minute video · 20 minute lab
**Lab:** `uv run tools/lab.py start 10`

A change is not finished when the tests pass. It is finished when someone
else can review it and merge it. Claude Code can do every mechanical step:
branch, commit, push, open the pull request with `gh`. What stays with you is
what goes out under your name.

## Before you commit

```bash
git status --short     # only your change? leave out LAB.md, ISSUE.md, .env
git diff --stat        # the size matches the request
git diff               # read it, Lesson 06
uv run pytest -q       # the check, yourself, once
```

Then let Claude commit, or do it yourself. One change per commit. The
message says what changed and why, in a sentence a stranger could read.

## The description is yours

Claude will draft a pull request description. Drafts tend to be long,
confident and padded: "This PR aims to enhance the robustness of…".
Reviewers recognise the style, and some projects close pull requests for it.

A reviewer wants four things, briefly:

1. **What was wrong**, in the user's terms.
2. **What changed, and why that fixes it.**
3. **How it was tested**: the command, so they can run it.
4. **What it closes**, and how AI was used, if the project asks.

Read the draft against the diff. Cut what a reviewer doesn't need. Check
every claim: if it says "all tests pass", you ran them.

## The project's rules come first

Before you open a pull request anywhere you don't own:

- Read `CONTRIBUTING.md`. Some projects want an issue first.
- Look for an **AI policy**. Some projects require a disclosure line or an
  `Assisted-by:` trailer. Some accept no AI-assisted changes at all.
- Check that nobody else has an open pull request for the same thing.

An agent makes it cheap to open ten pull requests. Maintainers' time did not
get cheaper. One careful pull request is worth more than ten fast ones.

## Review and CI

- Run `/code-review` on your branch before you ask a person.
- When CI fails, give Claude the failing job's log, not "CI is red".
- Answer a review comment with the fix and one short line naming the commit.
- `/ship` opens the pull request, gets a review and works on feedback and
  failing checks; `/steward` watches an open one. You merge the pull request
  yourself. Keep auto-merge off unless you mean it, so a person approves
  the merge.

Now the [exercise](exercise.md).
