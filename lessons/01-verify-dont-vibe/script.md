# Video script: Verify, don't vibe: how this course works

Target length: about 3 minutes.

## Scene 1: Title
visual: slide
layout: title
title: Claude Code for Engineers
bullets:
- Verify, don't vibe.

> {Claude Code|Clawd Code} can change a codebase faster than you can read
> the change. That is the whole problem.

> Your name is on the commit. So the job is not typing the code any more.
> The job is making sure the code is right. This course is about that job.

## Scene 2: What is different
visual: slide
layout: cards
title: What is different here
bullets:
- Existing code | A project with tests, legacy code and hidden problems.
- Graded labs | Seventeen labs. Each check prints pass or fail.
- Real runs | Terminal scenes come from recorded sessions.
- Kept current | Checked against the docs every 15 days.

> Four things make this course different. First, you work on existing code.
> A small project with tests, a legacy corner, and problems nobody has found.

> Second, the labs are graded. Seventeen of them. Each one has a check that
> prints pass, or not yet.

> Third, what you see in the terminal is real. Every session in these videos
> was recorded, and the transcript is in the repository.

> Fourth, the course is kept current. Every fifteen days, its facts are
> checked against the documentation.

## Scene 3: Four causes
visual: slide
layout: steps
title: When a session goes wrong, it is one of four things
bullets:
- Claude couldn't see something
- Claude had no check to run
- A rule was requested, not enforced
- A default cost too much

> Here is the idea the whole course hangs on. When a session goes wrong, it
> is almost always one of four things. One. {Claude|Clawd} couldn't see
> something. A
> decision from a meeting, say.

> Two. {Claude|Clawd} had no check to run. So it stopped when the work looked done.

> Three. A rule was requested, when it needed to be enforced.

> Four. A default cost more than the task was worth. Each lesson takes one of
> these, and turns it into something you practise.

## Scene 4: Set up
visual: terminal
focus: 1-2 | 3-4 | 5-7
notes:
- On Windows: install Git for Windows, and type these in Git Bash
- Any recent version of Claude Code
- uv installs Python for you
code:
```
$ git clone https://github.com/thejesh23/claude-code-for-engineers
$ cd claude-code-for-engineers
$ claude --version
2.1.332 (Claude Code)
$ uv run pytest -q practice
.........................                                    [100%]
25 passed in 0.09s
```

> Let's set up. It is the same on Windows, Mac and Linux. On Windows, install
> Git for Windows first, and type the commands in Git Bash. Clone the course
> repository, and go into it.

> Check that {Claude Code|Clawd Code} is installed. Any recent version is
> fine. The course says which version it was last checked against.

> Then run the practice project's tests, with {uv|U V}. Twenty-five pass.
> That is your starting point.

## Scene 5: The labs
visual: terminal
focus: 1-5 | 6-11
code:
```
$ uv run tools/lab.py status
02  first-fix                    · not started
03  read-the-code                · not started
04  what-claude-cant-see         · not started
…
$ uv run tools/lab.py start 02
On branch lab-02.
  added practice/ledgerly/tests/test_money_thousands.py

The brief is practice/ledgerly/LAB.md. Work in practice/ledgerly/, then run:
  uv run tools/lab.py check 02
```

> The labs are run by one small tool. Status lists them. A lab has the same
> number as its lesson.

> Start puts you on a new branch, adds the lab's files to the practice
> project, and tells you where the brief is. When you think you are done, you
> run check. The checks are held out. They live outside the directory
> {Claude|Clawd} works in, the way a reviewer does.

## Scene 6: Stop doing
visual: slide
title: Habits you can drop
bullets:
- IMPORTANT, in capitals, in your instructions
- "Think harder" in your prompts
- Worrying about the context window first
- Describing your file layout to Claude

> One more thing before we start. If you learned this tool a while ago, some
> habits are now busywork. Shouting in capitals.

> Asking it to think harder.

> Treating the context window as your main worry.

> Describing your file layout. Each was good advice once. The models caught
> up, and the official guidance changed. We will replace each one as we go.

## Scene 7: Next
visual: slide
layout: title
title: You own the diff
bullets:
- Next: the loop, and your first fix.

> So. You own the diff. Next, you will watch how {Claude Code|Clawd Code}
> actually works, and make your first fix in code you didn't write.
