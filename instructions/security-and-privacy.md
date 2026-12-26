# Security and Privacy Preferences

Use this file whenever work touches secrets, accounts, permissions, channels, public repos, logs, user data, or external services.

## Never commit or publish

- API keys, tokens, app passwords, OAuth state, private keys, cookies
- production `.env` files or live config with secrets
- user/channel IDs, allowlists, route IDs, or private contact lists unless explicitly intended and safe
- session logs, chat transcripts, local databases, memory stores, or tool traces
- private personal facts in public working documents or test fixtures

Fixtures and examples use obviously fake data (`TELEGRAM_USER_ID=0000000000`, example domains, placeholders). A public working-preference repository may describe personal taste, never private memory, host secrets, session histories, or identifying operational data. Owner-facing or public reports summarize an issue without raw secrets, local paths, tracebacks, config, or IDs, and say that host-local logs can be inspected separately.

## Permission boundaries

Use the current granted action set under the [root authority boundary](../AGENTS.md#local-and-remote-authority); access to a system is not permission to change it, and an already-authorized step within scope needs no fresh ask. Seek approval before crossing an ungranted boundary, including:

- pushing commits, opening or updating pull requests, merging, publishing releases, deploying, or otherwise changing remote/public state
- rotating credentials or changing account security
- posting publicly or sending messages/emails to real people
- purchasing services or incurring unusual cost
- deleting data or running destructive commands
- changing production permissions, firewall rules, OAuth scopes, or deploy keys
- exposing private data to a new person, service, or provider, or any other action with production impact or an effect that would surprise the owner

Routine local administration and credentialed read-only lookups may be covered by an existing grant; privilege or credential use alone doesn't demand renewed permission. Confirm the grant covers the exact target and effects. Preserve explicit stop and approval gates; a broad cleanup request is not blanket deletion authority.

## Accounts and sandboxing

- Keep secrets out of code; make providers and accounts configurable and migratable. Give bots scoped, revocable app tokens rather than broad access to a person's own accounts.
- Sandbox where it earns its keep: code or content from outside authors, imported packages, and untrusted input. First-party code from the owner or their own agents runs normally when the host is already isolated; sandboxing everything adds friction without reducing real risk.

For risky changes, check untrusted input reaching shell, SQL, paths, templates, eval, redirects, URLs, deserialization, or regexes; auth and session boundaries; tenant and user data separation; dependency and install-script risk; logs and error messages; and default permissions and failure modes.
