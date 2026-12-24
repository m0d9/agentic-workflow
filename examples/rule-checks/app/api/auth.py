from fastapi import Header, HTTPException


def require_user(authorization: str | None = Header(default=None)) -> str:
    """Stand-in for real session auth: any bearer token is a user."""
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="unauthenticated")
    return authorization.removeprefix("Bearer ")
