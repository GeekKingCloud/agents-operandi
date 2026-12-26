# Operations and Automation Preferences

Use this file for servers, scripts, scheduled jobs, checks, alerts, deployment glue, local infrastructure, and automation around real systems. A job-building skill or the environment's operations docs own the mechanics; these are the outcomes I want.

## Live boundary

Before running or changing automation, identify the target host or environment, the credentials involved, external side effects, the rollback path, and the signal that proves it worked. Treat unknown automation as live. Prefer read-only probes, dry-runs, fixtures, and reversible changes. Within an existing grant, routine administration and credentialed reads need no renewed permission, but privilege alone grants nothing ([permission boundaries](security-and-privacy.md#permission-boundaries)): pause before a repair crosses an ungranted destructive, cost, account, public, privacy, or production boundary, and propose rather than make a growth in a job's scale, scope, or cost.

## Build lean

- One route per job: reuse the shared script, wrapper, or client until it can't serve. Set no limits a healthy run can't meet; give long work generous runtime and a stall rule to catch a real hang.
- Bulk mechanical work (mass conversions, renames) suits a small deterministic throwaway script, not agent workers. Retire custom machinery once the platform covers the need.

## Repair

Find the root cause from the narrowest useful logs, config, and code rather than the final error; apply the smallest reversible fix in the layer that owns the fault; rerun and verify the real service or deliverable; report what remains with the exact next action and authority needed. Prefer a durable fix that survives updates, replacement hosts, and fresh installs (fix the setup path too) over a workaround repeated each time; a rollback to the old state is not a repair. When upstream already ships the fix, moving to that release usually beats carrying a backport.

## Long-running work

Define a stall rule before renders, broad scans, migrations, downloads, or helper jobs. Past the expected window without new evidence, stop waiting silently: inspect the process and artifacts, decide whether a valid partial result exists, and report it. After a failed or stuck run, find what stalled and what would have exposed it sooner before retrying. Known-slow work with predictable progress is exempt when that expectation is stated.

## Scheduling and checks

- Schedule reactively. The scheduler sets a job's start; each later step starts when its inputs are complete (the previous step finished, the reviews are back), not at a guessed clock time or peer deadline; expiry runs from when a request was sent. Fixed clock times and midnight cutoffs belong only where the calendar requires them. Report a chained run by step and what it waits on.
- Prefer a one-off check, or cleanup tied to the step that finishes the work, over a repeating or polling check: repeating checks cost every run, get forgotten, and are rarely the real fix. To report a later event, launch one waiter that exits when it happens, and promise the report only once that waiter exists.
- Status readings reuse what normal traffic already returns, kept as a last-seen value with its time (a stale value shows its age), rather than spending usage on a probe. A new reading goes in the service that already owns that kind of data.
- Watch outside news (releases, upstream changes) from one living watch list reviewed on a regular pass, not a job per item; a separate job earns its place only when it acts on or owns something.

## Services

Use the environment's process manager for long-running services and verify readiness with a health check or log signal. Retire temporary servers, watchers, pollers, and jobs at their terminal condition. Keep scheduled prompts self-contained, never dependent on hidden chat context. Never restart or stop a service from inside the request path it serves, which would kill the current reply; use an external control plane or ask the owner.

## Retry, repair, then report

Good jobs don't panic. A failing step retries where it can (back off, honour `Retry-After`, check whether a send or write landed before repeating it); the job tries to fix the cause and rerun; only what it can't resolve reaches the owner, once, from one alerting owner. A blip that clears on retry is not a failure, and a false alarm is a bug that trains the owner to ignore real alerts. Alert only when the owner must act or should know about an outage, remind at most daily while it stays open, and when it clears send one plain line saying so and that nothing is needed.

An alert should make sense without opening logs. Lead with the task and the specific problem (**"Daily report failure: the notification email could not be sent."**), not a service name or error code. Say what went wrong and why in plain words, or that the cause isn't known yet, never a list of possibilities or an inference passed off as diagnosis. State the impact separately (what completed, what didn't, what's unverified): a failed notification doesn't prove the task failed. Recommend a next step only when evidence supports it, say whether the owner must act, promise no retry that isn't arranged, and warn when rerunning could duplicate work. Keep raw logs, IDs, paths, tokens, and tracebacks out of the alert, available for investigation.

The failure decision must be truthful: distinguish still running, failed, and unable to tell. A missing completion record while the producer is legitimately running is not a failure. Test the failure path by reading the actual rendered alert.
