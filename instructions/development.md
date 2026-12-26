# Development Preferences

Use this file for implementation, debugging, refactoring, tests, repository maintenance, Git work, and development-tool choices.

## Understand Before Editing

- Read the nearest `AGENTS.md` and the relevant `README.md`, `STYLE.md`, `CONTEXT.md`, nested guidance, plans, and test documentation.
- Inspect the actual implementation, recent history, current branch/worktree state, and existing checks. Do not reason only from filenames, summaries, or intended architecture.
- Identify the behavior owner, public contract, local conventions, and narrowest proof of success.
- When the design or API is uncertain, run a bounded spike with a concrete question. Keep throwaway code outside production paths and remove it when the question is answered.

## Implementation Taste

- Make the smallest behavior-owning change that solves the current problem, taking the first option that works: not needed at all, already in this codebase, a platform feature, an installed dependency, and only then new code.
- Before broadening a bounded request into longer-term or production-ready work, present narrow and expanded options with the material time, complexity, and maintenance tradeoffs, then get the owner's choice.
- Match local architecture, naming, error handling, dependency choices, and formatting unless changing them is part of the request.
- Preserve released public interfaces and contracts with demonstrated consumers unless a breaking change is requested and its migration cost is understood. Do not assume backward compatibility is a goal merely because an old name or shape exists.
- For unreleased, internal, one-shot, or agent-operated tools without active consumers or persisted state, prefer the clean requested change. Do not add aliases, duplicate fields, migration branches, deprecation periods, or other compatibility shims unless a real compatibility requirement is identified.
- Add a helper, module, class, abstraction, or configuration surface only when it owns a real concept, removes demonstrated repetition, or protects an important boundary.
- Handle only cases that can happen. Avoid defensive code for impossible states, broad catches that hide failures, toggles or options nobody uses, compatibility shims with no active consumer, and cleanup unrelated to the requested outcome. Leaning down keeps the protections that matter: input checks where untrusted data enters, permission checks, data-loss handling, security, and accessibility.
- Whatever the edit breaks (callers, tests, fixtures, docs) is fixed in the same change, and a cause shared by several places is fixed once where it lives.
- When the consumer is another capable coding agent, prefer a clear contract, examples, and falsifiable checks over automation that tries to make the agent's decisions for it. Deterministic code should protect bytes, structure, protocol, or another mechanical invariant—not editorial, architectural, or situational judgment.
- Use the supported operating and threat model, not the strongest imaginable adversary. Accept and document low-value edge cases rather than growing a local utility into security or orchestration infrastructure.
- Comment tricky invariants, surprising edge cases, and external constraints. Do not narrate obvious code or preserve stale reasoning.
- Clean up files, branches, scaffolding, flags, and documentation made obsolete by the change; mention unrelated drift instead of silently expanding scope.

## Finish the Implementation

After the requested behavior works and before final verification or commit, review the task diff and directly affected flow for unnecessary scaffolding, speculative flexibility, brittle tests, narration, and residue, preserving behavior, trust boundaries, durable coverage, and supported compatibility; this is not permission for a broad refactor. One deliberate diff review can finish a small change; the [implementation finish workflow](../workflows/implementation-finish.md) owns substantial implementation or concrete residue. Retire small, exact, clearly task-owned debris directly; use the [workspace cleanup workflow](../workflows/workspace-cleanup.md) for substantial or multiple resources, or non-trivial ownership, reversibility, or risk.

## Tests and Verification

When expected behavior is clear, prefer a concrete failing test or reproduction before the fix. Confirm that it fails for the right reason, implement the minimal correction, rerun the focused check, then broaden only when the changed surface warrants it.

Match proof to the changed behavior and preserve repository-required gates. The [verification workflow](../workflows/verification.md) owns focused versus broad check cadence, exact-candidate proof, and evidence invalidation; do not add a second cadence here.

If no formal test harness exists, use the closest real proof: typecheck, lint, build, smoke command, fixture, snapshot inspection, dry-run, or source-backed manual verification. Do not change a test merely to make it pass, and do not contort production behavior around a bad assertion. A test that fails after a change or upgrade is fixed with equal or stronger coverage, not skipped.

Commit durable tests when they protect an observable contract, regression, edge case, security boundary, or workflow expectation that could plausibly break again; a small, low-impact fix can rest on the existing suite plus evidence in the PR. Do not promote every temporary probe into permanent test scaffolding. That workflow owns [what deserves a test](../workflows/verification.md#what-deserves-a-test), proof states, provenance, and final claims.

## Git and Work Location

- Inspect `git status`, branch, worktrees, and relevant history before editing.
- Work in the current checkout for small isolated changes when safe. Prefer a dedicated branch and isolated worktree for substantial work, concurrent work, risky experiments, or when another agent may touch the original checkout.
- Local commits are allowed when they create useful checkpoints or a reviewable unit. Include only intended changes and use the repository's commit convention.
- Report the exact repository or worktree path, branch, local commits, and remaining uncommitted state, so completed work isn't left hidden in an unnamed worktree.
- Follow the [root authority boundary](../AGENTS.md#local-and-remote-authority) for pushes, pull requests, merges, tags, releases, and deployments. Use the current granted action set; ask only for a useful next step that falls outside it.
- Before any authorized publication, inspect the diff and status, run the relevant checks, and report skipped proof or residual risk honestly.

### Commit and push cadence

Keep each local commit semantically atomic: one cohesive purpose, with its directly required tests, documentation, configuration, migrations, or generated artifacts and no unrelated cleanup, so it can be reviewed and reverted alone. Do not manufacture micro-commits or deliberately broken intermediate states; when an ordered stack is clearer or required, make its dependencies explicit and keep the delivered stack coherent. A commit boundary doesn't call for a push or a broad verification run, and Git reversibility is not a substitute for the owning rollback workflow.

Once the task authorizes remote work on the branch, accumulate related commits and push them together at an integration, review, or delivery checkpoint rather than spending CI on each intermediate state. Push sooner when remote continuity matters: before a foreseeable interruption or handoff, a user-requested stop or task switch, a blocking state, approaching session, context, or usage limits, another credible risk of losing the checkout, or a concrete collaboration, review, dependency, or backup need. Report the exact pushed state and pending checks; a safety checkpoint is not a readiness claim.

Without current remote authorization, commit locally and hand off the exact path, branch, and hashes instead. This cadence never creates publication permission by itself.

## Default Development Loop

A capable coding agent working directly in its native harness is the default: it can inspect, plan, implement, verify, review, and iterate without orchestration machinery added just because it exists. For a demonstrated durable-coordination need, read the [AutoDev reference](autodev.md); it is not a dependency of ordinary implementation.

When software work adds or changes agent-facing project documentation, follow `workflows/repository-guidance.md` rather than inventing a second file taxonomy here.
