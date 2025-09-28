from contextlib import asynccontextmanager

import httpx
from fastapi import FastAPI

from backend.app.core.config import settings


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan: sets up a shared AsyncClient and provider path.

    - Decides the correct 'latest' path for the configured provider.
    - Creates a shared httpx.AsyncClient with base_url.
    - Stores both on app.state.
    """
    latest_path = "/v1/latest" if "exchangeratesapi.io" in settings.EXCHANGE_API_BASE else "/latest"
    app.state.latest_path = latest_path
    async with httpx.AsyncClient(base_url=settings.EXCHANGE_API_BASE, timeout=10) as client:
        app.state.http = client
        yield
