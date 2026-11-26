"""Vercel ASGI entrypoint for the Aegis-DeepSpace FastAPI application."""

import os
import sys

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from aegis_deepspace.server import app

__all__ = ["app"]
