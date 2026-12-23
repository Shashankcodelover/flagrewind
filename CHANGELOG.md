# Changelog

All notable changes to FlagRewind will be documented in this file.

## [0.1.1] - Unreleased
### Added
- `flagrewind init` creates a starter `flagrewind.yaml` with every environment read-only. It never overwrites an existing file.
### Fixed
- `flagrewind <command> --help` works without a config file.
- A missing config file now points to `flagrewind init`.
- Rules ranking no longer reports `not_flag_related` when the change journal has gaps. It reports `insufficient_evidence` instead.
- README install example used invalid command syntax and needed a config file that the package did not provide.

## [0.1.0] - 2026-11-26
### Added
- Strict Pydantic v2 configuration loader (`flagrewind.yaml`) and Typer CLI (`doctor`, `journal`, `watch`, `investigate`, `plan`, `apply`, `undo`, `report`).
- Pinned Flagsmith `v2.295.2` Docker Compose stack and idempotent bootstrap (`scripts/bootstrap.py`).
- Synthetic "Acme Checkout" FastAPI demo service (`demo_service/`) with frozen deterministic faults and traffic generator.
- HMAC-SHA256 Flagsmith webhook receiver, Admin audit-log poller, gap detector, AST code indexer, and evidence bundle builder.
- Deterministic rules ranker, validated OpenAI-compatible LLM ranker (Gemini free tier / local Ollama) with repair retry and labelled rules fallback, inverse planner, typed approval gate, allowlisted executor (drift exit `5`), recovery verifier, Rich 80-col/NO_COLOR reports, and redacted audit trail.
- P1 read-only Flagsmith MCP client (`mcp_reader.py`), `--notify-url` webhook support, 10-scenario synthetic drill suite (`drills/`), GitHub Actions CI, and documentation.
