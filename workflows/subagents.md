# Purposeful Sub-Agent Workflow

Use sub-agents when parallel investigation, independent judgment, or focused expertise materially improves the result. Task size alone doesn't justify delegation: every sub-agent needs a distinct role, and the task's complexity budget limits fan-out and review rounds.

## Roles

Roles are lenses and authority boundaries, not personas: a **proposer** develops the strongest practical approach; a **skeptic** challenges assumptions, complexity, and hidden failure modes; a **goal steward** guards the user's intent and acceptance criteria; a **verifier** checks what is actually proved; a **specialist** applies domain knowledge to a bounded surface. One agent may own an implementation slice while another stays read-only. For hard decisions, a proposer and skeptic can debate while the goal steward keeps it on the user's outcome.

## Dispatch

Give every sub-agent its role and concrete question; the exact repository, worktree, paths, revision, or artifact; context and assumptions to verify; what it may edit and must not do; the checks and evidence expected; the output shape and stop point (PR open, reviews requested, one status line); and a short plain name the owner could read on a status display. Independence comes from a clear lens and fresh judgment, not missing context, so never dispatch a vague "review this". Examples in a brief become its spec, so use only approved wording for anything the owner will see. Keep briefs lean both ways: pointers, not pasted logs, and a short summary back with details in files.

Avoid concurrent edits to the same files: prefer read-only parallel review while one owner integrates, or disjoint file ownership. Run many helpers from a queue with a few in flight.

Follow the environment's policy for sub-agent approval; where approval is required and not yet granted, ask before relying on delegated work. When the user, task, or a selected skill requires reviewer coverage, it is a hard gate: if it becomes unavailable, ask whether to wait, abort, or continue in an explicitly degraded mode, and never silently substitute self-review at normal confidence.

## Model routing

Route by responsibility and risk, not a fashionable name: the strongest tier for orchestration, architecture, hard debugging, and final judgment; a domain-matched worker for bounded specialist work; a cheaper worker for mechanical work whose errors are easy to spot; a strong, preferably independent reviewer for Roast, security, and release gates. Work produced on a weaker model gets a strong-model review before it ships. Cross-provider routing is a data-sharing decision: check privacy policy before sending private code or context. If a cheaper worker fails twice without new evidence, change the tier, role, brief, or approach. Choose models by [comparing options](verification.md#comparing-options), not reputation.

## Integration

Harvest finished results before spawning replacements, verify findings against the real source, and release finished threads. On a thread limit, harvest and close finished threads, then retry once before calling it a blocker. The orchestrator owns the final decision against the user's goal, source of truth, threat model, complexity budget, evidence, and simplicity. Findings are inputs, not requirements: don't vote, average opinions, or trust a confident summary unchecked.

### Convergence and stop rule

A finding doesn't silently enlarge the supported operating or threat model: give reviewers that boundary and the complexity budget up front, then disposition each finding as in scope, follow-up, disproved, or an accepted limit. Default to one broad review of the stable candidate and one focused confirmation of repaired blockers; another broad review needs a material redesign or an explicit requirement, not a wish for more confidence.

When two successive reviews expose new variants of the same mechanism, or each repair adds branches, exceptions, or fixtures without reducing owner-visible risk, stop patching. Revert the accretion, restate the user-visible invariant, and choose the smallest of a simpler structural check, ordinary reviewer judgment, a documented limit, or a different design. Escalate only when that changes behavior, risk, cost, authority, or the deliverable. When work changes category or moves to a separately authorized stage, checkpoint and start that stage in fresh context.

## Peer Review

Ask each reviewer in its own request naming the exact head, so each reviews independently in its own time, with no shared phases. Ask as soon as the candidate is ready, continue once every reply is back (expiry runs from when the request was sent), and don't poll. An approval says what the reviewer checked on that head; a fix agreed as a pre-merge condition belongs in a change request or the approval's text, not a bare approval.

## Reporting while work is pending

A dispatched reviewer or sub-agent is unresolved until harvested or declared non-material. While it could still change the recommendation, keep owner updates [provisional](../instructions/personal-assistant.md#provisional-status-and-action-ready-results); leave one running only when no outcome could alter the owner's action, and say so. Final reports name the roles used, what they examined, which findings changed the work, and any required lens that was unavailable.
