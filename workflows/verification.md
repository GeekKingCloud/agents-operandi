# Verification Workflow

Verification turns confidence into evidence.

## Choose the narrowest meaningful check

Start with the check closest to the changed behavior: a targeted test, reproduction, linter/typechecker, build, dry-run or fixture run, config validation, health check, static link/reference check, or source-backed manual review. Broaden only when the changed surface is shared, risky, or likely to affect unrelated areas.

## Verification cadence

Verification has a cost, so match its cadence to the evidence needed. While working, run the smallest reliable test case, filter, or reproduction that can falsify the changed behavior, not an entire file or suite after every small fix (use the smallest affected file or group when tighter isolation is unavailable or misleading). Accumulate related fixes and run broader intersecting checks once the batch is stable, at an integration, handoff, review, delivery, or risk checkpoint; when a broad run fails, iterate on the failing subset and rerun the broad check once that batch is stable.

Cost doesn't override proof: shared fixtures, cross-cutting behavior, security-sensitive changes, or required final gates may justify earlier or repeated broad runs, and later work that intersects a check's evidence reruns it (only that evidence, not every unrelated check). Run the project-required full gate on the exact PR, merge, or release candidate at its declared milestone, not during diagnosis, and don't push trivial experiments to use hosted CI as a debugging loop. When an interruption is imminent, make an already-authorized safety-checkpoint push first and record the pending proof; finish the gates on resume, before claiming readiness or delivery.

Selected workflows may offer alternative ways to establish the same claim. Their gates are not automatically cumulative: identify which procedure owns each material risk and omit overlapping proof.

## Evidence rules

- Run checks from the correct repository/root/environment, and capture real command names and pass/fail status.
- If a command fails due to setup, fix safe local drift once before escalating.
- If a check is skipped, state why and what would be needed to run it.
- A test that fails after a change or upgrade gets fixed, keeping equal or stronger coverage; skipping or loosening it hides the regression. Change a test only on purpose, and say why.
- Claim success only from current output on the right branch, read live.

## What deserves a test

A committed test is lasting proof that behavior someone relies on works, or that a real failure can't return. Worth one: behavior a user or caller relies on, a bug that actually happened, writes touching money, access, or data, trust boundaries, and public contracts. Not worth one: wording, markup, or snapshots, checks that a file or line exists, that a removed thing stays removed, private structure or call order, and near-duplicate variants. These cost upkeep and CI time while proving nothing a reader cares about; review judges wording.

For harnesses and regression tests, prove the check can fail when practical (write it before the fix, or sabotage the code briefly). A test that cannot fail is decoration.

## Comparing options

When choosing between models, prompts, guidance, tools, or designs, run the same representative tasks through each. Ship the candidate only if its quality is no lower beyond noise; among options of equal quality, the cheaper one wins. Report the result as better, worse, or cheaper at equal quality, and what was compared.

## Proof states and provenance

For substantial work, label final claims instead of reporting one blended outcome. Separate:

- **Verified:** a current-run check directly proved it.
- **Inferred:** it follows from evidence but was not directly checked.
- **Not checked:** no evidence either way.
- **Blocked:** a check was attempted but access, permissions, or the environment prevented it.
- **Next proof needed:** the narrowest check that would settle an open claim.

When freshness matters, such as reruns, releases, generated artifacts, or anything previously verified, also label evidence provenance: fresh, reused, summary-derived, local-only, reviewer-backed, or user-accepted. An exit code, a local pass, or a reviewer's agreement is not delivery proof; name what proves the actual goal and what only proved an intermediate step.

## Docs-only work

Docs-only changes still need verification: file references and links resolve, examples are coherent, private data is absent, and root and supporting docs don't contradict each other.

## Bounded completion pass

Before calling substantial work complete, compare the integrated result once against the requested outcome, explicit acceptance criteria, supported operating and threat model, and concrete risks observed during the task. Repair a real unmet criterion or regression and rerun the affected check. Do not create new requirements solely because another hypothetical counterexample, phrasing, or improvement can be generated; disposition accepted limits outside the task's threat model or complexity budget and stop when proportionate evidence demonstrates the requested outcome. If the bounded pass reveals task-diff residue, use the [implementation finish workflow](implementation-finish.md) for that concrete issue rather than beginning an open-ended critique loop.
