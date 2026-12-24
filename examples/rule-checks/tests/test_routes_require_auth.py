"""Rule: every route requires authentication unless it is on the public allow-list."""

from fastapi import FastAPI
from fastapi.dependencies.models import Dependant
from fastapi.routing import APIRoute
from fastapi.testclient import TestClient

from app.api.auth import require_user
from app.api.main import PUBLIC_ROUTES, app


def depends_on(dependant: Dependant, target: object) -> bool:
    return any(dep.call is target or depends_on(dep, target) for dep in dependant.dependencies)


def unprotected_routes(application: FastAPI, public: set[tuple[str, str]]) -> list[str]:
    found = []
    for route in application.routes:
        if not isinstance(route, APIRoute):
            continue
        for method in sorted(route.methods or ()):
            if (method, route.path) not in public and not depends_on(route.dependant, require_user):
                found.append(f"{method} {route.path}")
    return found


def test_every_route_requires_auth() -> None:
    assert unprotected_routes(app, PUBLIC_ROUTES) == []


def test_public_list_has_no_stale_entries() -> None:
    real = {(m, r.path) for r in app.routes if isinstance(r, APIRoute) for m in r.methods or ()}
    assert PUBLIC_ROUTES <= real


def test_the_check_catches_a_violation() -> None:
    leaky = FastAPI()

    @leaky.get("/export")
    def export() -> dict[str, str]:
        return {}

    assert unprotected_routes(leaky, set()) == ["GET /export"]


def test_protected_routes_reject_anonymous_calls() -> None:
    client = TestClient(app)
    assert client.get("/health").status_code == 200
    assert client.get("/me").status_code == 401
    assert client.post("/documents/summary", json={"text": "x"}).status_code == 401
    assert client.get("/me", headers={"Authorization": "Bearer u1"}).json() == {"user": "u1"}
