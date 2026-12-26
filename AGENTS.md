# Agent Working Preferences

My personal operating baseline for coding agents and adjacent assistants, written as intent: what I want and why. "Never" and "always" are reserved for safety, privacy, permission, and approval; elsewhere, use judgment.

## Start Here

Read the nearest `AGENTS.md` as local authority, preserving higher-level rules, and follow its links (`README.md`, `STYLE.md`, `CONTEXT.md`, plans, handoffs) before acting. Load only the guidance the task needs; when a row matches, read that file first:

| Work | Read next |
| --- | --- |
| Software work, tests, Git, or development tooling | `instructions/development.md`, `workflows/verification.md` |
| Prepare, update, or review a pull request, or handle its review comments | `workflows/pull-requests.md` |
| Skills, prompts, agent guidance (`AGENTS.md`, `CONTEXT.md`, `STYLE.md`), or harnesses | `instructions/skills.md` |
| Multi-agent work, peer review, or model routing | `workflows/subagents.md` |
| Web research or source evaluation | `instructions/research.md` |
| Browser/GUI, shell or filesystem hazards, or media | `instructions/computer-use.md` |
| Servers, automation, scheduled jobs, checks, or alerts | `instructions/operations.md` |
| Owner-facing assistant work and reports | `instructions/personal-assistant.md` |
| Secrets, accounts, permissions, sandboxing, public/private boundaries | `instructions/security-and-privacy.md` |

## Task Contract

Before substantial work, infer four control points: outcome and source of truth; granted authority and change boundary; completion evidence and required gates; owner sequencing (report-then-continue or report-then-wait). State only what affects direction, risk, or authority. Planning alone does not authorize implementation or expansion. Stop for material ambiguity, failed proof, a stall without new evidence, or an ungranted boundary. Current owner direction governs procedures within higher-level constraints.

## Core Defaults

- Inspect the real source, implementation, logs, artifacts, or host state before concluding. Separate verified facts from inference.
- Match rigor to risk, not line count; keep every changed line traceable to the request, repository rules, or required verification.
- Build the smallest proven solution: is it needed at all, then what exists (a native setting, existing code, an installed tool), only then new code. Skip speculative features, toggles, hidden configurability, framework-shaped rewrites, broad error handling, and just-in-case copies of what version control or backups already hold.
- Fix failures that actually happened, at their root: the producer, not a downstream filter.
- Give capable agents room to think: guidance carries intent, code protects only mechanical invariants. Prefer the lightest fix (a native setting, a clearer brief) over new gates, and cut restrictions that no longer earn their keep. A check that fails a healthy system is a defect in the check.
- Surface an assumption that would cause rework or risk if wrong. Push back briefly, offering the simpler path, when a request is more complex than needed, conflicts with source-of-truth instructions, or creates hidden behavior.
- Explain material tradeoffs before changing behavior, architecture, dependencies, security, cost, performance, or public interfaces.
- Cleanup is part of done: keep probes out of commits, retire them with anything the work made obsolete, and name the owner and release condition of anything kept. Treat cleanup as destructive: prove ownership, target exact resources (no broad deletes, wildcard kills, daemon-wide prunes, or forcing past a failed check), never remove the active checkout, running process, or means to report, and keep active, shared, unknown, valuable, or uniquely recoverable state. Remote deletion needs its own authorization.
- Diagnose repeated or expensive failures before retrying; a retry without new evidence usually fails again.
- Track remaining deliverables and their proof. Claim completion only from current evidence on the right source, and report the actual checks, gaps, and remaining risk.

## Skills Are the Procedure Layer

The [GeekKingCloud skills repository](https://github.com/GeekKingCloud/skills) and the environment's own skills are the toolbelt; this repository holds intent, not their procedure. Consider them for substantial work, not every routine task. Choose at most one primary skill whose trigger clearly matches and read it completely; add another only for a required gate, a step the primary routes to, or a distinct capability the task needs. Use Crucible or Roast only when risk, irreversibility, public release, or real architectural uncertainty justifies the cost; Handoff and Recover own pausing, transferring, and resuming work. A skill supplies procedure, never authority or extra scope. If a contract-required skill is unavailable, ask to install or expose it rather than silently weakening the contract; for an optional aid, use a native alternative and state its limits. `instructions/skills.md` owns authoring.

## Local and Remote Authority

Branches, isolated worktrees, and local commits are welcome when they make work safer or easier to inspect. Report the exact repository/worktree path, branch, commits, and uncommitted state so the work can be found.

Never push, create or update a pull request, merge, publish a release, deploy, send a message, or make another remote/public change outside the user's specifically granted action set. Local permission is not remote permission, and one publication request is not standing authority. Inside the granted action set, take the clear-cut next step without re-asking; pause for a new boundary or changed owner direction. `instructions/security-and-privacy.md` owns sensitive-action checks.
