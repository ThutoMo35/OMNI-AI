# Omnibrain AI

A standalone, hybrid, multi-agent research and discovery platform. Omnibrain AI is designed to coordinate independently reasoning AI agents, connect multiple model providers, investigate scientific and societal problems, and produce evidence-traceable outputs.

> **Status: foundation scaffold.** This repository contains an initial API and project structure. It is not yet a production research platform, does not execute autonomous experiments, and does not submit blockchain transactions.

## Approved project direction

- **Intelligence:** Hybrid cloud providers, local models, and distributed agents.
- **Deployment:** Hybrid local development and cloud deployment.
- **Blockchain:** Multi-chain adapters, initially testnet/devnet only.
- **Scope:** Scientific discovery and human problems across disciplines.
- **Model access:** Bring your own API keys (BYOK).
- **Native token:** Deferred.

## Architecture

- `backend/`: API, domain models, orchestration, research, verification, provider and chain adapters.
- `frontend/`: future web application.
- `contracts/`: reviewed smart-contract source and tests; no production contracts yet.
- `docs/`: architecture, security and roadmap.
- `tests/`: automated tests.
- `infra/`: local and cloud deployment assets.

## Quick start

Requires Python 3.11 or newer.

```bash
python -m venv .venv
# Linux/macOS
source .venv/bin/activate
# Windows PowerShell
# .venv\Scripts\Activate.ps1
pip install -e ".[dev]"
uvicorn omnibrain.api.main:app --reload
```

Open the API documentation at http://127.0.0.1:8000/docs and check http://127.0.0.1:8000/health.

Run tests:

```bash
pytest
```

## Safety and integrity principles

1. Agents must perform independent initial analysis before debate or consensus.
2. Agreement between models is not proof. Claims require traceable evidence and explicit uncertainty.
3. Research records must distinguish source observations, model-generated hypotheses, and verified findings.
4. External tools are allow-listed and permission-scoped. No arbitrary shell execution or unrestricted network access from agents.
5. Human approval is required for high-impact actions, external publication, blockchain writes, financial activity, and hazardous or regulated experimentation.
6. API keys and private keys must never be committed, logged, sent to agents, or stored on-chain.
7. Store only minimal, non-sensitive hashes/attestations on-chain. A hash proves integrity of a record, not the truth of its contents.
8. Use testnets/devnets until security, legal, operational and governance reviews are complete.

## Configuration

Copy `.env.example` to `.env` for local development. Keep real credentials out of Git. Provider integrations are intentionally not activated in this foundation scaffold.

## Roadmap

See [docs/ROADMAP.md](docs/ROADMAP.md) and [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## License

No license has been selected yet. Until one is added, all rights are reserved by default.
