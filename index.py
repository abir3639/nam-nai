"""Vercel ASGI entrypoint for the Aegis-DeepSpace FastAPI application."""

from aegis_deepspace.server import app

__all__ = ["app"]
