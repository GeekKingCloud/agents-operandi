# Development Preferences

Use this file for implementation, debugging, refactoring, tests, repository maintenance, Git work, and development-tool choices. Where the environment provides a coding-standards skill, it owns the detailed build, test, and review method; this file holds the preferences around it.

## Understand Before Editing

- Read the nearest guidance and test documentation, then the actual implementation, recent history, branch/worktree state, and existing checks. Don't reason only from filenames, summaries, or intended architecture.
- Identify the behavior owner, public contract, local conventions, and narrowest proof of success.
- When the design or API is uncertain, run a bounded spike with a concrete question, outside production paths, and remove it once answered.

## Implementation Taste

- Make the smallest behavior-owning change, taking the first option that works: not needed at all, already in this codebase, a platform feature, an installed dependency, and only then new code. Whatever the edit breaks (callers, tests, fixtures, docs) is fixed in the same change, and a cause shared by several places is fixed once where it lives.
- Before broadening a bounded request into longer-term or production-ready work, present narrow and expanded options with their time, complexity, and maintenance tradeoffs, and get the owner's choice.
- Match local architecture, naming, error handling, dependencies, and formatting unless changing them is the request.
- Preserve released interfaces with demonstrated consumers unless a breaking change is requested and its migration cost is understood. Backward compatibility isn't a goal merely because an old name exists: for unreleased, internal, one-shot, or agent-operated tools without consumers or persisted state, make the clean change, with no aliases, duplicate fields, deprecation periods, or other shims.
- Add a helper, abstraction, or configuration surface only when it owns a real concept, removes demonstrated repetition, or protects an important boundary. Handle only cases that can happen. Leaning down keeps input checks where untrusted data enters, permission checks, data-loss handling, security, and accessibility.
- When the consumer is another capable agent, prefer a clear contract, examples, and falsifiable checks over automation that makes its decisions for it. Deterministic code protects bytes, structure, protocol, or another mechanical invariant, not judgment.
- Design for the supported operating and threat model, not the strongest imaginable adversary; document low-value edge cases rather than growing a utility into infrastructure.
- Comment tricky invariants and external constraints, not obvious code or stale reasoning.
- Finish lean: once the behavior works, read the task diff for scaffolding, speculative flexibility, brittle tests, narration, and residue, and remove them without weakening behavior, trust boundaries, durable coverage, or supported compatibility. This is not licence for a broad refactor. Retire what the change made obsolete; mention unrelated drift instead of fixing it.

## Tests

When expected behavior is clear, prefer a failing test or reproduction before the fix, confirm it fails for the right reason, make the minimal correction, and rerun the focused check. Without a harness, use the closest real proof: typecheck, lint, build, smoke command, fixture, or dry-run. Don't change a test merely to make it pass or contort production code around a bad assertion. The [verification workflow](../workflows/verification.md) owns check cadence, [what deserves a test](../workflows/verification.md#what-deserves-a-test), and proof claims.

## Git and Work Location

- Inspect `git status`, branch, worktrees, and relevant history before editing. Use the current checkout for small isolated changes; prefer a dedicated branch and worktree for substantial, concurrent, or risky work, or when another agent may touch the checkout.
- Local commits are welcome as checkpoints or reviewable units, in the repository's convention. Report the exact path, branch, commits, and uncommitted state so finished work is never hidden in an unnamed worktree.
- Keep each commit semantically atomic: one purpose with its required tests, docs, config, or migrations, revertable alone, with no unrelated cleanup, micro-commits, or deliberately broken states. A commit boundary doesn't call for a push or a broad run, and Git reversibility doesn't replace the owning rollback path.
- Pushes, pull requests, merges, tags, releases, and deployments follow the [root authority boundary](../AGENTS.md#local-and-remote-authority). Once the task explicitly authorizes remote work on the branch, push related commits together at an integration, review, or delivery checkpoint rather than spending CI on each. Push sooner when continuity matters (a foreseeable interruption or handoff, a stop or task switch, a blocking state, approaching session or usage limits, or a collaboration or backup need) and report it as a safety checkpoint with its pending checks, not a readiness claim. Without remote authority, commit locally and hand off the exact hashes.
- [Pull requests](../workflows/pull-requests.md) owns preparing, describing, and reviewing them.

## Default Development Loop

A capable coding agent in its native harness is the default: it can inspect, plan, implement, verify, review, and iterate without orchestration added just because it exists. My AutoDev tools are experiments, worth their setup and state overhead only for a demonstrated need for durable decomposition, parallel ownership, recovery after interruption, auditability, or many coordinating agents:

- [`lumber-hack`](https://github.com/GeekKingCloud/lumber-hack) turns current and future state into a durable plan, ticket queue, and execution workflow;
- [`atoshell`](https://github.com/GeekKingCloud/atoshell) owns ticket state, dependencies, assignments, comments, and status;
- [`g8ldfish`](https://github.com/GeekKingCloud/g8ldfish) ("goldfish") runs and verifies already-defined tickets in parallel, without deciding what to build.

Choosing one authorizes no installation, agents, cost, or external action. To evaluate them, run the same representative task directly, under Crucible, and through the full pipeline within the task's constraints; report a blocked arm rather than substituting one, and judge delivery quality, effort, recovery, and proof rather than novelty.
