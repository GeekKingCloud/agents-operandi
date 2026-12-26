# AGENTS

This repository is the public backup of my working preferences for coding agents and adjacent assistants. It is built for how I work. It is not a generic starter kit, a copy-this-repo onboarding system, or an attempt to make one configuration suit everyone.

The root `AGENTS.md` is the small, predictable entry point. It contains the durable rules that should be visible every time and routes task-specific work to focused files that agents load only when relevant. Specialized reusable procedures and review machinery live in [GeekKingCloud/skills](https://github.com/GeekKingCloud/skills) instead of being copied here as competing rubrics. Small local workflows may own durable personal policies that this baseline itself needs to route.

## Structure

| Path | Responsibility |
| --- | --- |
| `AGENTS.md` | Core preferences, task contract, routing, skill policy, and authority boundary. |
| `instructions/development.md` | Software work, testing taste, Git practices, and the native-agent default. |
| `instructions/autodev.md` | Specialized tool selection and comparison for durable coordination. |
| `instructions/skills.md` | Skill selection policy, and writing skills, prompts, guidance, and harnesses. |
| `instructions/research.md` | Source hierarchy and evidence-backed synthesis. |
| `instructions/computer-use.md` | Browser/GUI interaction, shell/filesystem hazards, and media creation/delivery. |
| `instructions/operations.md` | Automation, scheduling, checks and alerts, long-running jobs, and safe repair. |
| `instructions/personal-assistant.md` | Owner-facing communication, reports, and autonomy boundaries. |
| `instructions/security-and-privacy.md` | Secrets, permissions, sandboxing, publishing, and private data. |
| `workflows/subagents.md` | Purposeful roles, dispatch, peer review, and integration. |
| `workflows/implementation-finish.md` | Proportional cleanup of AI-heavy scaffolding, brittle tests, narration, and residue after behavior works. |
| `workflows/verification.md` | Checks, comparing options, proof states, provenance, and evidence boundaries. |
| `workflows/pull-requests.md` | Pull-request preparation, content, review requests, and publication boundaries. |
| `workflows/pull-request-reviews.md` | Evidence-bound review of a pull request or accumulated change set. |
| `workflows/review-comments.md` | Proportionate handling and disposition of review comments. |
| `workflows/handoff.md` | Restart-safe state and exact work-location reporting. |
| `workflows/workspace-cleanup.md` | Safe retirement of task-created files, processes, worktrees, containers, and other resources. |
| `workflows/repository-guidance.md` | Ownership split for `AGENTS.md`, `CONTEXT.md`, `STYLE.md`, and related files. |
| `templates/TASK-BRIEF.md` | Durable task control state when a brief helps. |
| `templates/PLAN.md` | Verification-linked plan, for work that needs a durable plan. |
| `templates/HANDOFF.md` | Restart-safe location, state, proof, and next action. |
| `scripts/check-agents.py` | Link, reachability, entry-point size, and public-repository privacy checks. |

This shape follows the useful part of the [AGENTS.md convention](https://agents.md/): a predictable agent entry point with repository-specific guidance. The extra files are an explicit routing system; agents do not automatically load arbitrary linked Markdown, so the root says what to read and when.

## Design Choices

- Personal preferences beat broad portability. Public visibility lets others borrow ideas, but does not weaken my defaults.
- Guidance states intent and its reason, so capable agents can apply it to cases it didn't foresee. Absolutes are kept for safety, privacy, permission, and approval.
- The root remains compact. Detailed software, research, computer-use, operational, and assistant preferences live with their owning task type.
- Skills own specialized reusable procedures and review machinery. Small local workflows own durable personal policies that need more detail than the root should carry; they do not duplicate a skill.
- Sub-agents need a reason to exist. Roles such as proposer, skeptic, goal steward, verifier, and specialist create useful tension and evidence instead of parallel noise.
- A capable coding agent working directly in its native harness is the default development loop. `lumber-hack`, `atoshell`, and `g8ldfish` remain useful experiments for durable decomposition, ticket state, and parallel execution when those costs are justified.
- Local work is easy to authorize and inspect. Remote publication needs specific authority; an already-granted step within the current scope does not need repeated permission.

## Editing This Repository

A change refines; it loses nothing useful. Merge a new lesson into the file that already owns its topic, drop what it supersedes, and check every preference, safety, and approval rule in the previous version of a touched file (git history) still has a home, unless it is deliberately retired with its reason. Any new file must earn its place by owning guidance that is both useful and expensive to load on every task.

Run the repository checks after changes (`python` on Windows):

```sh
python3 scripts/check-agents.py
git diff --check
```

The checker guards what code can judge: local links resolve inside the repository, every guidance file is reachable from `AGENTS.md`, the root stays within its size budget, and no common secret or private-home-path pattern appears. Whether the guidance reflects how I work is a review question, not a wording test.
