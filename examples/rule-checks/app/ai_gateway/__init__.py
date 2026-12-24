"""The only package allowed to import AI SDKs. Everything else calls `summarize`."""

from app.ai_gateway.client import summarize

__all__ = ["summarize"]
