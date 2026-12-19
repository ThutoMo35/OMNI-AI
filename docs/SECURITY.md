# Security Baseline

- Treat all user input, retrieved documents and agent messages as untrusted data.
- Never execute model-generated shell commands, code, SQL or smart-contract transactions automatically.
- Use provider-specific credentials stored in a secret manager; never expose secrets in prompts, logs, traces or agent-to-agent messages.
- Apply least-privilege scopes, per-user isolation, quotas, rate limits and audit logging.
- Require human approval for external publication, high-impact decisions, financial actions, blockchain writes and hazardous or regulated experiments.
- Use allow-listed data connectors and record source URL, retrieval time, license/access conditions and content hash.
- Keep personal and confidential research data off public chains.
- A content hash supports integrity checking; it does not establish factual correctness.
- Before production, complete threat modelling, dependency scanning, penetration testing, privacy review, key-management review and incident-response planning.
