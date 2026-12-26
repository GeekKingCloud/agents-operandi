# Skills and Guidance

Use this file when authoring or changing skills, prompts, agent guidance, or harnesses, or resolving a skill-selection question. Routine use of a well-matched skill doesn't trigger it. The root's [skills section](../AGENTS.md#skills-are-the-procedure-layer) holds selection policy.

## Using skills

- In the [GeekKingCloud skills repository](https://github.com/GeekKingCloud/skills), `README.md` is the catalog, each complete `SKILL.md` is the source of truth, and its nearest `AGENTS.md` governs edits there.
- Read a user- or repository-required skill completely and follow its gate within current authority. Read only the references a skill routes to, and use its scripts and templates rather than re-creating them.
- Don't copy, install, vendor, or sync skills elsewhere unless asked. Never silently simulate a required reviewer gate or replace it with a weaker improvised one; an unrelated missing skill is no reason to block.
- Distinguish source checkouts from installed copies, cached versions, generated output, and summaries; when the latest skill matters, read the source the user names and report its revision.

| Need | Route |
| --- | --- |
| High-risk implementation or release hardening | Crucible to orchestrate, Roast as a strict gate, or both for distinct purposes |
| Blunt code, architecture, plan, or release-risk review | Roast |
| Collaboration history and durable preference discovery | `coach` |
| Find a prior coding-agent conversation | `scour` |
| Pause or transfer unfinished work; resume after interruption | Handoff; Recover |
| Publish an authorized change to GitHub | The environment's GitHub procedure |
| Accessibility, SEO, agent-readiness, security, media, or other specialist work | The matching domain skill |

Task length alone doesn't justify Crucible or Roast. Tell reviewers the real threat model and complexity budget, and reject findings that chase theoretical completeness at the expense of the goal.

## Writing guidance, skills, and prompts

Write intent, not rules: what the person wanted, why, and in which situation, so a capable reader can handle cases the text didn't foresee. Keep "never" and "always" for safety, privacy, permission, and approval; elsewhere absolutes overpower judgment. A skill guides a capable agent toward the goal rather than specifying a turnkey program; add scripts only for repeated mechanical operations or invariants that prose can't hold.

- Merge a lesson into the best existing home in the highest layer that needs it, dropping what it supersedes and fixing what is stale. Appending, or building machinery for one incident, is how guidance bloats.
- Distilling means update (stale to current), distil (duplicates, contradictions, bad phrasing; a contradiction resolves to the owner's latest decision), and prioritise (safety, standing decisions, and common tasks first; rare detail last or in a reference). Keep preferences, decisions, safety rules, approval gates, and lessons from real failures with their reason. When unsure, keep it and flag it.
- Feedback from the owner sets direction; others' feedback is evidence to weigh.
- Custom skills and layers are temporary: retire one once the platform covers it natively.

Changes to skills, prompts, agent policies, evals, and tool wrappers are behavior changes: name the behavior or failure mode, its source of truth, and its consumers, and keep wording durable rather than fitted to one transcript or model quirk. Prove a behavior change by behavior where it matters (an A/B run of old and new text on realistic scenarios, by [comparing options](../workflows/verification.md#comparing-options), in an existing harness); otherwise review it. Pinning wording, or checking that a file or line exists, proves nothing. Add a mechanical check only for an important mechanical invariant, show it can fail, keep it offline and synthetic, and require explicit opt-in for live messages, credentials, production services, scheduled jobs, or other side effects. For MCP and other tool surfaces, document access, read-only versus mutating actions, credential storage, cost and rate limits, side effects, dry-run behavior, smoke proof, and rollback.

## Repository guidance files

`AGENTS.md` owns how agents work there (reading order, commands, constraints, authority, proof); `CONTEXT.md` owns why the project exists (architecture, domain, ownership, rationale); `STYLE.md` owns what good work looks like, with examples; a nested `AGENTS.md` owns a subtree's local rules without repeating the root; `tests/README.md` owns test layout and focused commands; a `HANDOFF.md` holds only active restart state. None is mandatory: add one only for a distinct trigger, a clear owner, and enough recurring value to justify another read hop.

Put the intended path and sources of truth near the top, say what each part owns and doesn't, mark canonical versus generated, provisional, or historical material, and give any maintained map its source and refresh method. Route supporting files explicitly from `AGENTS.md`, since agents don't load linked Markdown on their own. Secrets and private memory stay in host-local stores. After a change, check references, nested precedence, contradictions, privacy, and that the root stays compact.
