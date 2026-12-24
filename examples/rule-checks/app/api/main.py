from fastapi import APIRouter, Depends, FastAPI

from app.ai_gateway import summarize
from app.api.auth import require_user

app = FastAPI()

# Routes anyone may call. Adding to this list is a reviewed decision, not a default.
PUBLIC_ROUTES = {("GET", "/health")}


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


documents = APIRouter(prefix="/documents", dependencies=[Depends(require_user)])


@documents.post("/summary")
def document_summary(body: dict[str, str]) -> dict[str, str]:
    return {"summary": summarize(body.get("text", ""))}


@app.get("/me")
def me(user: str = Depends(require_user)) -> dict[str, str]:
    return {"user": user}


app.include_router(documents)
