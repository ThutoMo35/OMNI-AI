# Omnibrain AI Architecture

## System layers

1. **Experience layer:** research workspaces, project dashboards, human review and governance.
2. **API layer:** authentication, authorization, request validation, audit events and rate limits.
3. **Orchestration layer:** task decomposition, agent lifecycle, delegation, bounded messaging and workflow state.
4. **Intelligence layer:** provider adapters, local inference, capability-based routing and cost controls.
5. **Research layer:** source discovery, retrieval, evidence extraction, provenance and citation verification.
6. **Verification layer:** independent analysis, adversarial review, reproducibility checks and uncertainty reporting.
7. **Knowledge layer:** relational records, vector retrieval and a provenance-aware knowledge graph.
8. **Integration layer:** allow-listed MCP tools, A2A-compatible agent connections and external data services.
9. **Attestation layer:** chain-specific adapters for signed hashes and minimal provenance attestations.

## Agent workflow

A research task should proceed through scoped intake, independent agent analyses, evidence collection, hypothesis formation, attempted falsification, independent review, human approval where required, and a versioned report. Agents must not treat model consensus as scientific validation.

## Data placement

Research content, prompts, datasets, personal data and model outputs remain off-chain. A blockchain may contain a minimal hash, timestamp, signer identity and pointer to a separately permissioned record. Never put API credentials, wallet secrets or confidential data on-chain.

## Initial implementation boundary

The current API only accepts and retrieves research problem records in process memory. It does not yet implement authentication, persistent storage, agent execution, external model calls, source crawling or blockchain writes.
