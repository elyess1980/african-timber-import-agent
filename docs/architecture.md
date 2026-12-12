# Architecture

## Components
- API: FastAPI (`api/main.py`), auth by API key, `/health`, `/chat`, `/webhook`.
- Orchestration: LangGraph StateGraph (`orchestration/graph.py`), supervisor routes only, 4 specialists.
- Guardrails: `governance/guardrails/safety.py` (NFKC, injection, PII placeholders, tidy_answer).
- Tools: `tools/registry.py`, RAG screening, SQL allow-list, idempotency.
- Data: Postgres + pgvector (planned), Redis cache (planned).
- Memory: LangGraph checkpointer (MemorySaver dev).

## Verified in live run
- `import api.main` OK.
- `/health` returns `{"status":"ok"}` (Docker).
- Guardrails tests: 4 passed.
- RAG check: kept 1 doc.
- Supervisor check: json_schema.
- Eval routing: 24/24.
- Webhook HMAC + idempotency: tested.
- Docker build and health: OK.

## NOT verified
- Real Postgres/Redis connectivity.
- PII scan in real container logs.
- Full `/chat` end-to-end with LLM answer.
- Persistent idempotency across restarts.
- LLM judge answer quality (only routing tested).
EOF