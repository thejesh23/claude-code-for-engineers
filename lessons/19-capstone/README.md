# Lesson 19: Capstone: a real change in a repository you care about

**Time:** 2 minute video · 2 to 4 hours
**You'll need:** a repository of your own, or one you contribute to

The labs had a brief, a check and a reference solution. Your own work has
none of those. The capstone is one real change, start to merged, where you
supply all three.

## Pick the change

Small and real: a bug with a reproduction, a missing test, a function nobody
wants to touch, a documented behaviour that isn't true. Not a rewrite. Not a
new project.

If the repository isn't yours, read `CONTRIBUTING.md` and the project's AI
policy first (Lesson 10). Some projects accept no AI-assisted changes.
Respect that, and pick another.

## The checklist

Copy this into a file and tick it as you go.

**Before**

- [ ] I can say what "done" looks like in one sentence.
- [ ] There is a check Claude can run: a test, a build, a script. If there
      wasn't, I made one first. (05)
- [ ] I wrote down what Claude can't see: the decisions, the constraints,
      the command that runs the check. (04)
- [ ] For a feature: there is a short spec with what is out of scope, and
      steps I can review one at a time. (14)
- [ ] I am on a branch, with a clean tree. (09)

**During**

- [ ] I watched the first minute. (02, 09)
- [ ] For a bug: a failing test came before the fix. (05)
- [ ] I asked for evidence: commands and output. (05)
- [ ] For a failure I didn't understand: the cause came before the fix. (15)
- [ ] When it went wrong twice, I cleared and re-prompted. (09)

**After**

- [ ] I read the diff: tests first, then size, then code, then the claim. (06)
- [ ] A reviewer that didn't write it looked at it: `/code-review` or a
      read-only subagent. (06, 11)
- [ ] I ran the real thing, not only its tests. (16)
- [ ] `git status` shows nothing I didn't ask for. (13)
- [ ] The pull request description is mine, short, and every sentence is
      checkable. (10)
- [ ] It says how AI was used, where the project asks. (10)

**Once it is merged**

- [ ] Anything I corrected twice is now a line in `CLAUDE.md`. (04)
- [ ] Anything that must never happen again is a hook or a deny rule. (07)

## Then look back

In Lesson 01 you wrote down a time an AI tool gave you code that looked
right and wasn't. Which box on this list would have caught it?

## Share it

Open a discussion or an issue on the course repository with a link to your
merged change and one thing the checklist caught. Those stories go into
future updates of the course.
