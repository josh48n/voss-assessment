import os
import json
import pytest
import respx
import httpx

from fastapi.testclient import TestClient
from backend.app.main import app


@pytest.fixture(autouse=True)
def set_env(monkeypatch):
    # Ensure we use the default provider in tests
    monkeypatch.setenv("EXCHANGE_API_BASE", "https://api.exchangerate.host")

@pytest.fixture()
def client():
    # Use context manager to ensure FastAPI lifespan runs and app.state is initialized
    with TestClient(app) as c:
        yield c


def test_convert_success_usd_to_zar(client):
    with respx.mock(base_url="https://api.exchangerate.host") as mock:
        mock.get("/latest").mock(
            return_value=httpx.Response(200, json={"rates": {"ZAR": 18.123456}})
        )
        resp = client.get("/api/convert", params={"base": "USD", "target": "ZAR"})
        assert resp.status_code == 200
        data = resp.json()
        assert data["base"] == "USD"
        assert data["target"] == "ZAR"
        assert abs(data["rate"] - 18.123456) < 1e-9


def test_convert_same_currency(client):
    resp = client.get("/api/convert", params={"base": "ZAR", "target": "ZAR"})
    assert resp.status_code == 200
    assert resp.json()["rate"] == 1.0


def test_convert_unsupported_currency(client):
    resp = client.get("/api/convert", params={"base": "JPY", "target": "ZAR"})
    assert resp.status_code == 422 or resp.status_code == 400


def test_provider_error_status(client):
    with respx.mock(base_url="https://api.exchangerate.host") as mock:
        mock.get("/latest").mock(return_value=httpx.Response(500))
        resp = client.get("/api/convert", params={"base": "USD", "target": "ZAR"})
        assert resp.status_code == 502


def test_provider_unexpected_payload(client):
    with respx.mock(base_url="https://api.exchangerate.host") as mock:
        mock.get("/latest").mock(return_value=httpx.Response(200, json={"unexpected": True}))
        resp = client.get("/api/convert", params={"base": "USD", "target": "ZAR"})
        assert resp.status_code == 502
