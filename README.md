# ibge_mcp

A learning project, built with production-grade practices: a Python backend over **massive
Brazilian public data** (by municipality), exposed as a REST API (FastAPI), as MCP tools (FastMCP),
and through an LLM agent (PydanticAI + Claude on AWS Bedrock).

> Status: **Phase 0 – Foundation**. See the [roadmap](learning/roadmap.md).

## Quickstart

Requirements: [uv](https://docs.astral.sh/uv/) and `make` (Docker comes in step 00-04).

```bash
make install        # create .venv from uv.lock + install git hooks
make run            # http://127.0.0.1:8000/docs
make check          # lint + typecheck + tests
```

## Learning docs

Start with the [architecture diagrams](learning/architecture/README.md) for the big picture.
Everything else (why each tool exists, decisions, a step-by-step journal, runbooks) lives in
[`learning/`](learning/README.md). AI assistants start at [`AGENTS.md`](AGENTS.md).
