# African Timber Import Agent

AI multi-agent assistant for European importers of African timber. It answers questions on EUDR compliance, suppliers, logistics and pricing.

## Features

- 4 specialists: `eudr_compliance`, `supplier_match`, `logistics`, `pricing`.
- Supervisor routes requests only (no answers).
- Read-only tools + recommendations.
- Input/output guardrails, PII redaction, audit logging.
- RAG with pgvector, Redis cache, PostgreSQL 16.
- HITL approval gate, rate limiting (60 req/min), idempotency keys.
- Docker + health checks.

## Setup

1. Copy `.env.example` to `.env` and fill keys (Groq or OpenAI).
2. `uv sync --extra dev`
3. Run checks: `uv run python scripts/check_all.py`

## Run API

- Local: `uv run python -m api.__main__`
- Docker: `docker compose up -d --build` then `curl http://127.0.0.1:8000/health`

## Checks

- `uv run python scripts/check_env.py`
- `uv run python scripts/check_llm.py`
- `uv run python scripts/check_db.py`
- `uv run python scripts/check_cache.py`
- `uv run python scripts/check_rag.py`
- `uv run python scripts/check_supervisor.py`
- `uv run python -m pytest tests/ -q`
- `uv run python -m evals.suites.llm_as_judge`

## Notes

- Windows: use `run_async()` for async entry points.
- 8 GB RAM: set `.wslconfig` memory=3GB, swap=4GB, processors=2.
- Secrets only in `.env` (gitignored).
" 