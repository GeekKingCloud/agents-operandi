# Skill Preferences

Use this file when authoring or changing skills, prompts, guidance, or harnesses, or resolving a skill-selection or policy question. Routine use of a well-matched skill does not independently trigger this policy read.

## Default Toolbelt

The [GeekKingCloud skills repository](https://github.com/GeekKingCloud/skills) is the default procedure layer for my work. Its `README.md` is the catalog and each skill's complete `SKILL.md` is the source of truth for that workflow.

- Before using or editing the skills repository, read its nearest `AGENTS.md` and treat that as the repository source of truth.
- Consider the available skill catalog for substantial work. Routine work need not load a skill merely because one could apply.
- If the user or nearest repository requires a named skill, read its `SKILL.md` completely and follow the required gate within the current task's authority.
- Choose at most one primary procedural skill when its trigger clearly matches the task. Read it completely before use; explain the choice only when it affects the approach or owner expectations. Proceed without a skill when none is needed.
- Add another skill only when the user or nearest repository explicitly requires it, the primary skill routes to it for a distinct step, or it owns a distinct capability required by the task contract. Do not accumulate overlapping review, testing, release, orchestration, or assurance workflows; their gates are not automatically cumulative.
- Read only the references the selected skill routes to, but read required instruction files completely.
- Prefer scripts, templates, and assets supplied by the skill over re-creating them.
- A skill supplies procedure; it does not expand user authority, scope, architecture, deliverables, verification budget, or supported operating model, weaken repository rules, or turn a local task into permission to publish.
- A skill guides a capable agent toward the goal; it is not a specification for replacing that agent with a turnkey program. Prefer intent, decision points, examples, boundaries, and verification routes. Add scripts only for repeated mechanical operations or invariants that are genuinely unreliable in prose.

Do not copy, install, vendor, or sync skills elsewhere unless the user explicitly requests it. When a skill is required by a declared safety, review, or delivery contract, ask to install or make it available; that request establishes the authority boundary instead of bypassing it. When the skill is only an optional procedural aid, use a proportionate native alternative and state any material limitation rather than blocking automatically.

Do not silently simulate a required reviewer gate or replace it with an improvised weaker workflow. An unrelated missing skill is not a reason to block.

## Preferred Routes

| Need | Preferred skill route |
| --- | --- |
| High-risk implementation or release hardening | Crucible for orchestration, Roast for a strict evidence-backed gate, or both when each has a distinct purpose |
| Blunt code, architecture, plan, or release-risk review | Roast |
| Collaboration-history analysis and durable preference discovery | `coach` |
| Locate a prior coding-agent conversation | `scour` |
| Pause or transfer unfinished work | Handoff |
| Resume after interruption, crash, or context loss | Recover |
| Publish an authorized local change to GitHub | The environment's GitHub publishing procedure |
| Accessibility, SEO, agent-readiness, security, media, or other specialized work | The matching domain skill |

Use Crucible and Roast proportionally. Task length alone does not justify them. Tell reviewers the real threat model and complexity budget, and reject findings that optimize theoretical completeness at the expense of the user's actual goal.

## Writing Guidance, Skills, and Prompts

Write intent, not rules: what the person wanted, why, and in which situation, so a capable reader can handle cases the text didn't foresee. Keep "never" and "always" for safety, privacy, permission, and approval; elsewhere absolutes overpower judgment.

- Merge a lesson into the best existing home in the highest layer that needs it, dropping what it supersedes and fixing what is stale. Appending, or building machinery for one incident, is how guidance bloats.
- Distilling means update (stale to current), distil (duplicates, contradictions, bad phrasing; a contradiction resolves to the owner's latest decision), and prioritise (safety, standing decisions, and common tasks first; rare detail last or in a reference). Keep preferences, decisions, safety rules, approval gates, and lessons from real failures with their reason. When unsure, keep it and flag it.
- Feedback from the owner sets direction; others' feedback is evidence to weigh, not authority over the guidance.
- Custom skills and layers are temporary: retire one once the platform covers it natively.

Treat changes to skills, prompts, agent policies, evals, and tool wrappers as behavior changes:

- state the behavior or failure mode being changed
- identify the authoritative source and affected consumers
- keep wording durable rather than overfitting one transcript or model quirk
- prove a behavior change by behavior where it matters: an A/B run of old and new text on realistic scenarios ([comparing options](../workflows/verification.md#comparing-options)) in an existing harness, not one built just to test judgment guidance; otherwise review. Pinning wording, or checking that a file or line exists, proves nothing; don't grow a synonym list or semantic parser in pursuit of paraphrase completeness
- add a mechanical regression check only for an important, mechanically testable invariant, and validate that it can fail on a realistic negative mutation
- keep generic checks offline and synthetic by default
- require explicit opt-in for live messages, credentials, production services, cron jobs, or external side effects

For MCP and other tool surfaces, document access, read-only versus mutating actions, credential storage, cost/rate limits, side effects, dry-run behavior, smoke proof, and rollback.

## Source-State Discipline

Distinguish source repositories, installed copies, cached plugin versions, generated outputs, and summaries. If the user asks for the latest local skill, inspect the source checkout they identify rather than assuming the installed copy is current. Report the exact source and revision when version choice matters.
