# AGENTS.md

This file is the working contract for every human and agent in this repository. Read it, and the
spec section your task points to, before changing anything. If a task conflicts with a rule here,
stop and ask in the pull request.

## 1. Rules that must never break

Each rule names the check that enforces it. A rule without a check is a bug in this file.

| # | Rule | Enforced by |
|---|---|---|
| 1 | No secrets anywhere: not in code, config defaults, tests, images or CI. Secrets live in the secret manager; local secrets are generated into git-ignored files. | gitleaks in pre-commit and CI |
| 2 | Every endpoint requires authentication, except an explicit public allow-list. | `tests/architecture/test_routes_require_auth.py` |
| 3 | Tenant and access scope come from the authenticated session, never from the request body or query. | authorization tests |
| 4 | Tenant isolation uses PostgreSQL row-level security, forced on every tenant table. | test that lists tenant tables and fails on any without a policy |
| 5 | Only `services/ai_gateway` imports AI SDKs. Everything else calls the gateway. | `tests/architecture/test_ai_boundary.py` |
| 6 | Parameterized SQL only. | Ruff `S608` |
| 7 | TLS verification always on. Errors return a safe envelope with a request ID and no stack trace. | Ruff `S501`, API tests |
| 8 | Money is stored as integers in the smallest currency unit. No floats. | type checks, unit tests |
| 9 | Schema changes only through a migration file. | migration check in `make test` |
| 10 | Every background job is safe to run twice: idempotency keys on every job and payment call. | unit tests |
| 11 | LLM answers cite their sources, validated on the server. If the documents don't support an answer, say so. | evaluation set with unanswerable questions |

## 2. What agents may and may not do

- Work only inside this repository. Never read or copy anything outside it.
- Work on a feature branch. Never push to `main`, never merge, never change repository settings.
- No access to production, real customer data or cloud credentials. Seeds, fixtures and screenshots use synthetic data only.
- Infrastructure: write the code and run `make infra-check`. Never plan or apply. The owner applies with their own credentials.
- No new decisions. Anything the spec doesn't cover becomes a question in the pull request, with a suggestion.
- One agent per working tree. For isolated checks, use your own stack name and ports, and tear down only your own stack.
- Never run commands that stop, reset or delete the owner's running services, volumes, databases or files (`docker compose down -v`, `git reset --hard`, `git clean`, force-push) unless asked in this session.
- If files change that you did not edit, stop and say so before continuing.

## 3. Commands

- `make test`: everything, in Docker: lint, formatting, type checks, unit and API tests, end-to-end tests and screenshots of every screen at 1440 and 390 px. It must pass before a pull request opens.
- `make up` / `make down`: the dev stack for manual testing. Use `make`, not `docker compose` directly.
- `make infra-check`: format, validate and test infrastructure code without credentials.
- A new check goes into `make test` first. CI only calls `make` targets, so no check exists only in CI.

## 4. Pull requests

- Small pull requests, Conventional Commits, squash-merge.
- Use the pull request template. Start with the five-line owner summary in plain language.
- List every changed file under `.github/workflows/` or `infra/` at the top of the summary.
- Merge needs green checks, an independent review agent's approval and the owner's own merge.
- Review rounds: two or three for tooling and infrastructure; whatever remains goes under "Not done". No limit for anything that touches money, the ledger or tenant isolation.

## 5. Keeping this file true

- When you introduce a convention, update this file in the same commit.
- When an agent breaks a rule and nothing failed, add the check before fixing the code.
