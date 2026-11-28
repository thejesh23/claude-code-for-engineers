# What is already on Udemy, and what this course does differently

Checked on 2026-11-27 with a logged-out search for "claude code" on Udemy
(relevance order, then the Free filter). Ratings and counts are as shown that
day. Re-check before each launch decision; the list moves fast.

## The paid courses

| Course | Instructor | Rating (ratings) | Length | What it is |
|---|---|---|---|---|
| The Complete Claude Code & Claude Cowork Masterclass [2026] | Ryan Ahmed | 4.5 (13,226) | 25 h, 187 lectures | Everything in the Claude apps, for all audiences. Bestseller |
| AI Coder: Complete Claude Code & Coding Agents Course | Ed Donner, Ligency | 4.5 (14,163) | 16.5 h | A tour of every coding agent: Claude Code, Copilot, Codex, Cursor |
| Claude Code - The Practical Guide | Maximilian Schwarzmüller | 4.4 (18,382) | 3 h, 55 lectures | Feature tour: setup, CLAUDE.md, plan mode, MCP, subagents, skills, hooks, plugins, loops |
| Claude Code Masterclass | The Net Ninja | 4.6 (3,066) | 7 h | Feature tour while building a web app |
| Claude Code Bootcamp for Developers, QA & IT Professionals | Madan Reddy | 4.4 (1,780) | 11 h | Feature tour with projects |
| Complete Claude Code Course: Beginner to Advanced | Matheus Stangherlin | 4.5 (484) | 10 h | Feature tour |
| AI SDLC: The AI-Native Software Engineer in the Agentic Era | Ed Donner | 4.8 (262) | 10 h | Process across agents: the closest in spirit to this course |
| 2027 Claude Code: Software Engineering, SDLC & CI/CD | Laxmi Kant | 5.0 (19) | 7 h, 126 lectures | SDLC, MCP, GitHub Actions |
| Agentic Coding with Claude Code: Spec-Driven Microservices | Mehmet Ozkaya | 4.7 (32) | 8.5 h | Spec-driven build of new microservices |
| Claude Code -The Ultimate Guide! Build Websites & SaaS Apps | Arjun Janananda | 4.5 (619) | 5 h | Build new apps from an idea |
| Claude Code for Busy Developer (Weekend Crash Course 2026) | Bhrugen Patel | 4.6 (235) | 2.5 h | Short feature tour |
| Claude Code - Complete AI-Assisted Software Development | Harsha Vardhan | 5.0 (1) | 29 h, 442 lectures | Everything, at length |

About twenty more follow the same two shapes: a feature tour, or "build an
app from nothing".

## The free courses

Twenty-odd results, almost none for engineers. The ones that mention Claude
Code are 30 to 120 minutes, rated 3.5 to 4.3, and are either "vibe coding"
for non-programmers, a teaser for a paid course, or about another product
(n8n, Zoho, Salesforce). The best-rated relevant one is a 30-minute list of
"104 best practices" (4.2, 10 ratings).

## What nobody is doing

1. **Graded practice.** Courses are watched. A few have Udemy coding
   exercises. None gives the learner an existing codebase and a check that
   says pass or fail on what they made the agent do.
2. **Existing code.** Nearly every project is built from an empty folder.
   Most engineering work is a change to code someone else wrote.
3. **Catching the agent when it is wrong.** No course trains the reviewer's
   eye: the loosened test, the fix written for one example, the swallowed
   error, the summary that says "all tests pass".
4. **Current advice.** Auto mode became the starting mode in v2.1.283. The
   official best-practices page now has a section called "What you can stop
   doing": shouting in CLAUDE.md, "think harder", micromanaging context,
   describing your file layout. Courses recorded earlier still teach those
   habits, and a screen recording is expensive to redo.
5. **Untrusted input.** Prompt injection through files and web pages is
   mentioned, if at all, in a sentence. Nobody has a drill for it.
6. **A free course for working engineers.** The free shelf is empty for this
   audience.

## This course

**Claude Code for Engineers: Verify, Don't Vibe.** About 43 minutes of video,
seventeen graded labs, free.

| | Most courses | This course |
|---|---|---|
| Unit of learning | A feature (hooks, MCP, skills…) | A reason sessions go wrong, and its fix |
| Codebase | New, built on camera | Existing, with tests, legacy code and planted problems |
| Practice | Follow along | Seventeen labs with held-out checks: pass or fail |
| The agent's mistakes | Edited out | The subject of Lessons 05, 06, 13, 15 and 16 |
| On screen | The instructor's screen | The terminal: real commands, real output, recorded Claude Code runs kept in the repository |
| Updates | "Updated 2026" in the title | Every 15 days: facts checked against the docs by a script, a "what changed" lecture re-recorded, dated |
| Length | 3 to 29 hours | 43 minutes of video, about 9 hours of labs |
| Price | $10 to $50 | Free |

The structure follows the four causes in Anthropic's own best-practices page
(Claude can't see something; it has no check to run; a rule needs to be
enforced; a default is costing too much), because that is what a learner will
find when they look things up afterwards.

### Why the 15-day update is believable

Lectures are rendered from text: scripts, terminal transcripts and a
narration voice. Changing a lecture is an edit and a re-render, not a
re-shoot. `tools/freshness.py` checks every version-sensitive claim against
the documentation page it came from and names the lessons to touch. See
[UPDATE-PLAYBOOK.md](UPDATE-PLAYBOOK.md).

### Risks, stated plainly

- **Synthetic narration.** Udemy passed it once (the first course) with an
  audio-quality advisory. The disclosure line and a human review of every
  video are not optional.
- **Not affiliated with Anthropic.** The landing page says so.
- **A free course cannot have Q&A or a certificate.** Fine for a first
  version; a paid edition needs the premium instructor application.
- **Labs need Python and uv.** The audience is engineers and CS students.
  The ideas carry to any language; the practice project is Python.
