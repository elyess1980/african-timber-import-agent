# African Timber Import Agent

[![Python](https://img.shields.io/badge/python-3.12-blue)]()
[![License: MIT](https://img.shields.io/badge/license-MIT-green)]()

AI multi-agent assistant for European importers of African timber. It answers questions on EUDR compliance, suppliers, logistics and pricing.

## Architecture

```
User -> FastAPI -> Supervisor (router) -> Specialist
                                      -> Tool loop (read-only)
                                      -> RAG (pgvector)
                                      -> Redis cache
```

Specialists: `eudr_compliance`, `supplier_match`, `logistics`, `pricing`.

## Features

- Supervisor routes requests only (no answers).
- Read-only tools + recommendations.
- Input/output guardrails, PII redaction, audit logging.
- RAG with pgvector, Redis cache, PostgreSQL 16.
- HITL approval gate, rate limiting (60 req/min), idempotency keys.
- Docker + health checks.
- Eval suite: 24 golden cases, LLM-as-judge.

## Setup

1. Copy `.env.example` to `.env` and fill keys (Groq or OpenAI).
2. `uv sync --extra dev`
3. Run checks: `uv run python scripts/check_all.py`

## Environment Variables

| Var | Description |
|---|---|
| `LLM_PROVIDER` | `groq` or `openai` |
| `LLM_MODEL` | primary model |
| `LLM_FALLBACK_MODEL` | fallback model |
| `GROQ_API_KEY` | Groq key |
| `OPENAI_API_KEY` | OpenAI key |
| `DATABASE_URL` | Postgres URL |
| `REDIS_URL` | Redis URL |

## Run API

- Local: `uv run python -m api.__main__`
- Docker: `docker compose up -d --build` then `curl http://127.0.0.1:8000/health`

## API

- `GET /health` - health check
- `POST /chat` - chat endpoint (requires API key)
- `POST /webhooks` - inbound webhooks (HMAC)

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