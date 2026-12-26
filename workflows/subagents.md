# Purposeful Sub-Agent Workflow

Use sub-agents purposefully when parallel investigation, independent judgment, or focused expertise materially improves the result. Task size alone does not justify delegation: every sub-agent needs a distinct contract-owned role, and the task's complexity budget limits fan-out and review rounds.

## Useful Roles

| Role | Contribution | Typical question |
| --- | --- | --- |
| **Proposer** | Develops a concrete approach or implementation slice. | What is the strongest practical solution? |
| **Skeptic** | Challenges assumptions, complexity, and hidden failure modes. | Why might this be wrong or needlessly elaborate? |
| **Goal steward** | Guards the user's intent, boundaries, and acceptance criteria. | Does this still solve the requested problem? |
| **Verifier** | Checks claims against source, behavior, commands, or artifacts. | What is actually proved, and what remains inferred? |
| **Specialist** | Applies relevant domain knowledge to a bounded surface. | What would an expert in this risk area catch? |

Roles are lenses and authority boundaries, not decorative personas. One agent may own a bounded implementation slice; another may be read-only. For difficult decisions, a proposer and skeptic can form a useful debate while the goal steward prevents the argument from drifting away from the user's outcome.

## Dispatch Contract

Give every sub-agent:

- its role and the concrete question it must answer
- exact repository, worktree, paths, revision, or artifact
- relevant source context and assumptions to verify
- scope, ownership, files it may edit, and actions it must not take
- evidence expectations and checks it should run
- required output shape and its stop point (for example: PR open, reviews requested, checks green, one status line)
- a short plain name the owner could read on a status display

Do not dispatch vague requests such as “review this” or “help with the repo.” Independence comes from a clear lens and fresh judgment, not missing context. Examples in a brief become its spec, so use only approved wording for anything the owner will see. Keep briefs lean both ways: pointers rather than pasted transcripts or logs, and a short summary back with details kept in files.

Avoid concurrent edits to the same files unless the workflow explicitly supports reconciliation. Prefer read-only parallel review while one owner integrates, or give workers disjoint file ownership. Run many helpers from a queue with a small number in flight, not all at once.

## Approval and Required Gates

Follow the active environment and skill policy for sub-agent approval. If approval is required and has not been granted, ask before relying on meaningful delegated work.

When the user, task contract, or selected skill requires reviewer or sub-agent coverage, treat it as a hard gate. If that coverage becomes unavailable, stop and ask whether to wait, abort, or continue in an explicitly degraded local-only mode. Never silently substitute self-review and report normal confidence.

## Model and Provider Routing

Route by responsibility and risk, not a fashionable model name:

- strongest available reasoning/agentic tier for orchestration, architecture, difficult debugging, and final judgment
- domain-matched worker for a bounded specialist task
- faster/cheaper worker for mechanical search or transformation when errors are easy to detect
- strong, preferably independent reviewer for Roast, security, and release gates; work produced on a weaker model gets a strong-model review before it ships

Cross-provider routing is also a data-sharing decision. Check privacy and environment policy before sending private code or context to a different provider. If model availability or reviewer independence materially weakens a required gate, report it.

If a lower-cost worker fails twice without producing new evidence, change the model tier, role, brief, or approach instead of repeating the same dispatch. Choose between models by [comparing options](verification.md#comparing-options) on representative tasks, not by reputation.

## Integration

Harvest completed results before spawning replacements. Verify findings against the real source, transfer actionable items into the main plan, and release finished threads.

If a thread limit appears, wait briefly, harvest and close completed threads, then retry once before treating capacity as a blocker.

The orchestrator owns the final decision. Resolve disagreement against the user's goal, source of truth, supported operating/threat model, complexity budget, observed evidence, risk, and simplicity. Review findings are inputs, not requirements: do not implement machinery for a theoretical edge case just because a reviewer can construct it. Do not vote, average opinions, or accept a confident sub-agent summary without checking it.

### Convergence and stop rule

A reviewer finding does not silently enlarge the supported operating or threat model. Give reviewers that boundary and the task's complexity budget before they begin, then disposition each finding as in scope, out-of-scope follow-up, disproved, or an explicitly accepted limit.

Default to one broad review of the stable candidate when independent review is warranted. After repairing concrete blockers, use one focused confirmation of those findings plus the affected checks. Start another broad review only after a material redesign or when the owner or nearest repository explicitly requires it. Do not spawn replacement reviewers merely to increase confidence.

When two successive candidate reviews expose new variants of the same mechanism, or each repair adds vocabulary, branches, exceptions, retries, or fixtures without reducing owner-visible risk, stop the patch loop. Do not add another special case merely to satisfy the latest counterexample. Revert experimental accretion, restate the user-visible invariant, inspect whether the mechanism is appropriate, and choose the smallest of:

- a simpler structural or mechanical check;
- ordinary reviewer judgment for semantics code cannot bound honestly;
- a documented supported limit or accepted risk; or
- a different design when the mechanism itself is wrong.

Escalate to the owner only when that reassessment changes behavior, risk, cost, authority, or the promised deliverable. Otherwise apply the bounded correction and resume from a fresh exact candidate. Green checks and additional reviewers do not demonstrate convergence while the mechanism is still producing the same failure class.

When work materially changes category or scope, or moves from one durable stage to a separately authorized next stage, checkpoint the useful state and begin that stage in fresh context. Historical review posture and unspent delegation capacity do not carry forward as requirements.

## Peer Review

Ask each reviewer in its own request (a separate comment or message naming the exact head or revision), so each reviews independently and in its own time, with no shared phases or dependency on the other. Continue once every reply is back; expiry runs from when the request was sent. Ask in the same step the candidate is ready, then let the reviews arrive rather than polling for them. An approval says what the reviewer checked on that head; a fix agreed as a pre-merge condition belongs in a change request or the approval's text, not a bare approval.

## Owner-facing finality while work is pending

A dispatched reviewer or sub-agent is an unresolved dependency until its result is harvested or deliberately declared non-material. While it could still change the recommendation, instructions, scope, or safety claim, keep owner updates provisional as in [provisional status](../instructions/personal-assistant.md#provisional-status-and-action-ready-results). A non-material background task may remain only when its possible outcomes cannot alter the owner action; state that boundary explicitly rather than implying every check is complete.

Final reporting should name the purposeful roles used, what they examined, which findings changed the work, and any required lens that was unavailable.
