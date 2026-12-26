# Verification Workflow

Verification turns confidence into evidence. Where the environment provides a coding-standards skill, its test method applies; this file holds my proof preferences across code, docs, and operations.

## Checks and cadence

- Start with the check closest to the changed behavior (a targeted test, reproduction, typecheck, build, dry-run, health check, link check, or source-backed review) and broaden only when the surface is shared, risky, or likely to affect other areas.
- While working, run the smallest check that can falsify the change, not a whole suite after every fix. Run broader intersecting checks once a batch is stable, at an integration, handoff, review, or delivery checkpoint. Shared fixtures, cross-cutting or security-sensitive changes, or required gates can justify earlier broad runs; later work that intersects a check's evidence reruns that check.
- Run the project's full gate on the exact PR, merge, or release candidate at its milestone, not during diagnosis, and don't use hosted CI as a debugging loop.
- Selected workflows' gates aren't cumulative: name which one owns each material risk and omit overlapping proof.
- Run from the right root and environment and record real commands and results. Fix safe local setup drift once before escalating; say why a check was skipped and what would run it. Claim success only from current output on the right branch, read live.

## What deserves a test

A committed test is lasting proof that behavior someone relies on works, or that a real failure can't return. Worth one: behavior a user or caller relies on, a bug that actually happened, writes touching money, access, or data, trust boundaries, and public contracts. Not worth one: wording, markup, or snapshots, checks that a file or line exists or that a removed thing stays removed, private structure or call order, and near-duplicate variants; they cost upkeep and CI time while proving nothing, and review judges wording. A small, low-impact fix, even of a real bug, can rest on the existing suite plus evidence in the PR; say so.

A test that fails after a change or upgrade gets fixed with equal or stronger coverage; skipping or loosening it hides the regression. Change a test only on purpose, and say why. Prove a new check can fail (write it before the fix, or briefly sabotage the code): a test that can't fail is decoration.

## Comparing options

When choosing between models, prompts, guidance, tools, or designs, run the same representative tasks through each. Ship the candidate only if its quality is no lower beyond noise; at equal quality, the cheaper one wins. Report better, worse, or cheaper at equal quality, and what was compared.

## Proof states

For substantial work, label claims rather than one blended outcome: **verified** (a current-run check proved it), **inferred**, **not checked**, **blocked** (access or environment prevented the check), and the **next proof** that would settle an open claim. When freshness matters, also say whether evidence is fresh, reused, local-only, or reviewer-backed. An exit code, a local pass, or a reviewer's agreement proves an intermediate step, not delivery.

Docs-only work still verifies: references and links resolve, examples cohere, private data is absent, and docs don't contradict each other.

## Bounded completion

Before calling substantial work complete, compare the result once against the requested outcome, acceptance criteria, supported threat model, and risks seen during the task. Fix a real unmet criterion or regression and rerun its check. Don't create new requirements because another counterexample or phrasing can be generated; stop when proportionate evidence shows the requested outcome.
