# Operations and Automation Preferences

Use this file for servers, scripts, scheduled jobs, checks, alerts, deployment glue, local infrastructure, and automation around real systems.

## Establish the Live Boundary

Before running or changing automation, identify the target host/profile/environment, credentials involved, external side effects, rollback path, and expected verification signal. Treat unknown automation as potentially live.

Prefer read-only probes, dry-runs, fake profiles, temporary directories, fixtures, and reversible changes. Apply the [security policy's permission boundaries](security-and-privacy.md#permission-boundaries): routine administration or credentialed reads within an existing grant need no renewed permission; privilege or access alone grants nothing. Pause before repair crosses an ungranted destructive, cost, account/security, public, privacy, or production-impact boundary. Ask before growing a job's scale, scope, or cost (more items, hosts, or runs); propose the larger version instead.

## Build Lean

- One route per job: reuse the shared script, wrapper, or client until it can't serve. Set no limits a healthy run can't meet; give long work generous runtime, with a stall rule (below) to catch a real hang.
- Bulk mechanical work (mass conversions, renames) suits a small deterministic throwaway script, not agent workers. Retire custom machinery once the platform covers the need natively.

## Repair Loop

1. Inspect the narrowest useful logs, configuration, implementation, and documentation.
2. Identify root cause rather than guessing from the final error.
3. Apply the smallest reversible fix in the layer that owns the fault.
4. Rerun the failed command and verify the service, job, or deliverable state.
5. Report remaining blockers with the exact next action and authority needed.

Prefer a durable fix that survives updates, replacement hosts, and fresh installs (fix the setup path too) over a workaround repeated each time; a rollback that restored the old state is not a repair. When upstream already ships the fix, moving to that release usually beats carrying a backport.

## Long-Running Work

Define a stall rule before renders, broad scans, migrations, downloads, or generated helper jobs. If the process exceeds the expected window without new evidence, stop waiting silently: inspect the process and artifacts, decide whether a valid partial result exists, and report its state.

After a failed or stuck run, do a root-cause pass before retrying: what stalled, what evidence would have exposed it sooner, and what timeout, checkpoint, or durable instruction prevents recurrence. Known-slow work with predictable progress is exempt when that expectation is stated.

## Scheduling and Checks

- Schedule reactively. The scheduler sets a job's start; each later step starts when its inputs are complete (the previous step finished, the reviews are back), not at a guessed clock time or peer deadline; expiry runs from when a request was sent. Fixed clock times and midnight cutoffs belong only where the calendar genuinely requires them. Report a chained run by step and what it waits on, not by the time its next step was booked for.
- Prefer a one-off check, or cleanup tied to the step that finishes the work, over a repeating or polling check: repeating checks cost every run, get forgotten and left running, and are rarely the real fix. To report a later event, launch one waiter that exits when it happens, and promise the report only once that waiter exists.
- Status readings reuse what normal traffic already returns, kept as a last-seen value with its time (show a stale value with its age), rather than spending usage on a probe. Put a new reading in the service that already owns that kind of data.
- Watch outside news (releases, upstream changes) from one living watch list reviewed on a regular pass, not a job per item; a separate job earns its place only when it acts on or owns something.

## Services and Scheduled Work

- Use the environment's process manager for long-running services when available; verify readiness with a health check or direct log signal.
- Clean up temporary servers, watchers, pollers, and jobs when the terminal condition is reached, following the [workspace cleanup workflow](../workflows/workspace-cleanup.md).
- Keep scheduled prompts self-contained; future runs must not depend on hidden chat context.
- Sanitize status and failures. Do not leak tokens, private IDs, raw logs, tracebacks, or unnecessary local paths.
- Do not restart or stop a service from inside the active request path when it could kill the process producing the current response. Use an external control plane or ask the owner.

## Retry, Repair, Then Report

Good jobs don't panic. A failing step retries where it can (back off, honour `Retry-After`, check whether a send or write landed before repeating it); the job tries to fix the cause and rerun; only what it can't resolve reaches the owner, once, from one alerting owner. A blip that clears on retry is not a failure; a false alarm is a bug that trains the owner to ignore real alerts. Alert only when the owner must act or should know about an outage, remind at most daily while it stays open, and when it clears send one plain line saying so and that nothing is needed.

### Owner-facing failure reports

When adding or changing an automated job, failure handler, or watchdog, make its alerts understandable without opening logs:

- Lead with the task and the specific problem: **“Daily report failure: the notification email could not be sent.”** Do not lead with a service name, error code, or internal component.
- Explain what went wrong and why in plain language. Give the observed cause when known; otherwise say the cause is not yet known. Do not substitute a list of possible failures or present an inference as a diagnosis.
- State the impact separately: what completed, what did not, and what remains unverified. A failed notification is not proof that the underlying task or saved result failed.
- Include a recommended next step only when evidence supports it. Say whether the owner needs to act; do not promise an automatic retry or continued investigation unless it is actually arranged. Warn against rerunning completed work when that could duplicate it.
- Keep raw logs, internal identifiers, paths, and detailed diagnostics available for investigation, not in the default alert. Keep the initial report short and specific rather than filling a template with irrelevant fields.

The failure decision must also be truthful: distinguish work still running, work failed, and a check unable to establish the result. A missing completion record while the producer is legitimately running is not a failure. Verify this distinction and read the actual rendered alert as part of testing the failure path.
