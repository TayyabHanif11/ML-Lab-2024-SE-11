# Entry point for Vercel (it looks for a FastAPI instance called `app` in main.py).
from fastapi import FastAPI  # noqa: F401

from api.main import app  # noqa: F401  (the FastAPI instance)
