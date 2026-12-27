# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-12-27

### Added
- Initial public release
- Multi-agent assistant for EUDR timber import compliance
- Four specialists: EUDR compliance, supplier match, logistics, pricing
- Supervisor router (routes only, does not answer)
- Read-only tools with recommendations
- Input/output guardrails with PII redaction
- Audit logging
- RAG with pgvector and Redis cache
- HITL approval gate
- Rate limiting (60 req/min)
- Idempotency keys
- Health checks
- Docker support
- Eval suite: 24 golden cases, LLM-as-judge
- GitHub Actions CI (pytest)
- LICENSE, CONTRIBUTING, CODE_OF_CONDUCT, SECURITY

### Changed
- N/A

### Deprecated
- N/A

### Removed
- N/A

### Fixed
- N/A

### Security
- API keys stored as environment variables only
- PII redacted before LLM calls
- Secrets kept in `.env` (gitignored)