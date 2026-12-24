# One entry point for every check. CI calls these same targets, so no check exists only in CI.
SHELL := /bin/bash
.DEFAULT_GOAL := help
# Each agent's working tree gets its own Docker stack, named after its folder (override: make test STACK=feat-x).
STACK ?= $(notdir $(CURDIR))

.PHONY: help test checks backend-checks web-checks infra-checks e2e up down

help: ## List targets
	@grep -E '^[a-zA-Z_-]+:.*?## ' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  %-16s %s\n", $$1, $$2}'

test: checks e2e ## Everything: run this before opening a pull request

checks: backend-checks web-checks infra-checks ## Every static check and unit test

backend-checks: ## Ruff, strict mypy and pytest
	cd backend && uv run ruff check . && uv run ruff format --check . && uv run mypy && uv run pytest

web-checks: ## ESLint, TypeScript and Vitest
	cd web && pnpm lint && pnpm typecheck && pnpm test

infra-checks: ## Format, validate and test infrastructure code without cloud credentials
	cd infra && tofu fmt -check -recursive && tofu init -backend=false -input=false && tofu validate && tofu test

e2e: ## Playwright flows and screenshots at 1440 and 390 px, in this tree's own Docker stack
	docker compose -p $(STACK) -f compose.test.yaml up --build --abort-on-container-exit --exit-code-from e2e
	docker compose -p $(STACK) -f compose.test.yaml down

up: ## Dev stack for manual testing
	docker compose -p $(STACK) up -d --build

down: ## Stop this tree's dev stack only
	docker compose -p $(STACK) down
