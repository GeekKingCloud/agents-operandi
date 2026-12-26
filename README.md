# AGENTS

The public backup of my working preferences for coding agents and adjacent assistants. It is built for how I work: not a generic starter kit, an onboarding system, or one configuration meant to suit everyone. Others are welcome to borrow ideas.

`AGENTS.md` is the small entry point read on every task: durable rules, the task contract, the authority boundary, and a table routing each kind of work to the one file that owns it. Agents don't load linked Markdown on their own, so the root says what to read and when. This follows the useful part of the [AGENTS.md convention](https://agents.md/).

This repository is the one home of my working intent. Reusable procedure (review method, handoff and recovery, cleanup runbooks, coding standards) lives in skills such as [GeekKingCloud/skills](https://github.com/GeekKingCloud/skills) and in each environment's own docs, not restated here as a competing rubric.

## Design Choices

- Personal preferences beat broad portability; public visibility doesn't weaken my defaults.
- Guidance states intent and its reason, so capable agents can handle cases it didn't foresee. Absolutes are kept for safety, privacy, permission, and approval.
- The root stays compact; detail lives with the task type that needs it.
- Sub-agents need a reason to exist: roles such as proposer, skeptic, and verifier create useful tension and evidence instead of parallel noise.
- A capable agent in its native harness is the default development loop; `lumber-hack`, `atoshell`, and `g8ldfish` are experiments for when durable coordination earns its cost.
- Local work is easy to authorize and inspect. Remote publication needs specific authority; an already-granted step needs no repeated permission.

## Editing This Repository

A change refines; it loses nothing useful. Merge a new lesson into the file that owns its topic and drop what it supersedes. Check that every preference, safety, and approval rule in the previous version of a touched file (git history) still has a home, here or in a named skill, unless it is deliberately retired with its reason. Procedure a skill already owns stays in the skill. A new file must own guidance that is useful and too costly to load on every task.

```sh
python3 scripts/check-agents.py   # `python` on Windows
git diff --check
```

The checker guards what code can judge: local links and heading anchors resolve inside the repository, every guidance file is reachable from `AGENTS.md`, the root stays within its size budget, and no text file contains a common secret or private-home-path pattern (a file it can't read as UTF-8 fails rather than skipping the scan). Whether the guidance reflects how I work is a review question, not a wording test.
