# Rule checks

Two rules from `AGENTS.md`, each turned into a test that fails the build:

- **Only `app/ai_gateway` imports AI SDKs** (`tests/test_ai_boundary.py`). It parses every Python file, so an import buried inside a function still counts.
- **Every route requires authentication** unless it is on `PUBLIC_ROUTES` (`tests/test_routes_require_auth.py`). It walks FastAPI's dependency tree, so auth added on a router counts as well as auth on the route.

Each test file also proves its check catches a planted violation, so a check that silently stops working fails too.

```bash
pip install fastapi httpx pytest ruff mypy
pytest
ruff check . && mypy
```
