# How I build with agents

I write most of my code with coding agents (Claude Code, Cursor and Codex), often several at once. This repository shows the setup that makes that safe: the rules agents work from, the checks that hold them to those rules, and the review every change goes through before I merge it.

The repositories I use this on are private client and commercial work, so everything here is rewritten from scratch as templates and small working examples. Nothing is copied from those codebases.

## The loop

1. **I write the task, not the code.** Each task points to the part of the spec it implements. If the spec doesn't cover something, the agent doesn't decide. It asks the question in the pull request, with its suggestion.
2. **Agents work in parallel, one per working tree.** Each agent gets its own branch, its own folder and its own ports and Docker stack name, so two agents can run the full test suite at the same time without touching each other's containers or database. If an agent sees files change that it didn't edit, it stops and tells me.
3. **`make test` must pass before a pull request opens.** It runs everything: lint, formatting, type checks, unit and API tests, end-to-end tests, and screenshots of every screen on desktop and mobile. CI runs the same `make` targets, so no check exists only in CI.
4. **An independent review agent reviews the pull request.** It is a fresh session that did not write the code. It reads the diff against `AGENTS.md` and the spec, and its findings go back to the authoring agent. Tooling and infrastructure changes get two or three rounds; anything that touches money, the ledger or tenant isolation gets as many rounds as it takes.
5. **I review last and merge myself.** Agents never push to `main`, never merge, and never change repository settings.

## Rules live in the repository

Every repository has an `AGENTS.md` at the root. Claude Code reads `CLAUDE.md`, which only says `Read AGENTS.md.`, so every tool works from one file. It holds:

- **Rules that must never break**, each with the check that enforces it, for example: every endpoint requires authentication; tenant data is isolated with PostgreSQL row-level security; only one service may call AI providers; amounts are integers in the smallest currency unit; schema changes only through migrations.
- **What agents are not allowed to do**: no secrets anywhere, no access to production or real customer data, no cloud credentials. Agents write infrastructure code but never apply it; I apply it with my own credentials.
- **The exact commands** for tests, the dev stack and checks, and the traps that cost time before (for example, which images to pull from a mirror).
- **How a pull request must look** (see below).

When a new convention appears, `AGENTS.md` changes in the same commit. When an agent gets something wrong, I fix the cause rather than the output: missing context becomes a line in `AGENTS.md`, a rule that was broken without anything failing becomes a test, and a vague task becomes a clearer spec.

## Every rule has a check

A rule in a Markdown file is a suggestion. A rule with a failing test is a rule. The checks I rely on most:

- **Architecture tests**: one test fails if any module outside the AI gateway imports an AI SDK; another fails if any route is missing authentication. [`examples/rule-checks`](examples/rule-checks) has both, small enough to read in a minute.
- **Isolation tests**: a test lists every tenant table and fails if one has no row-level security policy.
- **Git hooks with pre-commit**: Ruff, a secret scanner (gitleaks) and file hygiene on every commit.
- **CI gates**: lint, strict type checks, tests, a licence allow-list, dependency audits, container image scans, and GitHub Actions pinned to commit SHAs.
- **Evaluations for LLM features**: fixed scenarios replayed against each prompt or model change and scored by a fixed judge, so a change is compared with the same yardstick every time.

## Pull requests written for the owner

The pull request template ([`templates/.github/pull_request_template.md`](templates/.github/pull_request_template.md)) starts with a five-line summary in plain language: what changed, whether it touches money, secrets or deployment, and what I need to do. If it changes a CI workflow or infrastructure file, those files are listed first. It ends with what wasn't done and open questions, so nothing unfinished hides inside a green pull request.

## What is in this repository

| Path | What it is |
|---|---|
| [`templates/AGENTS.md`](templates/AGENTS.md) | The rules file I start from, with the project-specific parts removed |
| [`templates/CLAUDE.md`](templates/CLAUDE.md) | Points Claude Code to `AGENTS.md` |
| [`templates/.github/pull_request_template.md`](templates/.github/pull_request_template.md) | Pull request template with the owner summary and merge checklist |
| [`templates/review-prompt.md`](templates/review-prompt.md) | The brief for the independent review agent |
| [`templates/Makefile`](templates/Makefile) | One `make test` that runs every check; CI calls the same targets |
| [`templates/.github/workflows/ci.yml`](templates/.github/workflows/ci.yml) | CI that runs the `make` targets and nothing else |
| [`templates/.pre-commit-config.yaml`](templates/.pre-commit-config.yaml) | Git hooks: Ruff, gitleaks, file hygiene |
| [`examples/rule-checks`](examples/rule-checks) | Two architecture tests that turn rules into failing checks, run in this repository's CI |

## Public work built this way

- [Bank Client Discovery Simulator](https://github.com/m0d9/bank-discovery-simulator): a training app where business students interview an AI bank client and get feedback from an AI coach. Its repository shows the gates in practice: pre-commit hooks, strict types, more than 800 tests across backend and frontend, an evaluation harness with a fixed judge, decision records and a secret scan over the full history.
- [MoudnaKit showcase](https://github.com/m0d9/moudnakit-showcase): architecture, benchmarks and security testing of a multi-tenant AI customer-support product I build and sell. 153 of its 247 commits were co-written with Claude Code.
- [Humr Al-Naam](https://apps.apple.com/app/id6794062759): an Arabic iPhone app with a React admin panel and a Supabase backend, which I built and launched solo. 280 of its 310 commits were co-written with Claude Code over about six weeks.

## About me

Mahmoud Abdelaziz, Senior AI Developer. I build production AI systems for banking, government and enterprise clients, mostly in Python with TypeScript front ends.
[Portfolio](https://m0d9.github.io/mahmoud-portfolio/) · [LinkedIn](https://www.linkedin.com/in/mahmoud-abdulaziz-1839a5229/)
