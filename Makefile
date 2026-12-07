# Shortcuts for common tasks. `make help` lists them. See learning/concepts/make.md.
.DEFAULT_GOAL := help
.PHONY: help install run lint format typecheck test check

help: ## List available commands
	@grep -E '^[a-z-]+:.*## ' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*## "}; {printf "  %-10s %s\n", $$1, $$2}'

install: ## Create .venv from uv.lock and install git hooks
	uv sync --frozen
	uv run pre-commit install

run: ## Start the API with auto-reload on http://127.0.0.1:8000 (docs at /docs)
	uv run uvicorn ibge_mcp.main:create_app --factory --reload

lint: ## Check lint and formatting (no changes)
	uv run ruff check .
	uv run ruff format --check .

format: ## Auto-fix lint issues and format code
	uv run ruff check --fix .
	uv run ruff format .

typecheck: ## Static type check (mypy --strict)
	uv run mypy

test: ## Run tests with coverage
	uv run pytest --cov

check: lint typecheck test ## Everything CI runs
