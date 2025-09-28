from typing import Optional

import httpx
from fastapi import HTTPException


SUPPORTED = {"ZAR", "USD", "EUR", "GBP"}


def validate_currencies(base: str, target: str) -> None:
    if base not in SUPPORTED or target not in SUPPORTED:
        raise HTTPException(status_code=400, detail="Only ZAR, USD, EUR, GBP are supported.")


async def fetch_rate(
    client: httpx.AsyncClient,
    latest_path: str,
    base: str,
    target: str,
    api_key: Optional[str] = None,
) -> float:
    if base == target:
        return 1.0

    params = {"base": base, "symbols": target}
    if api_key:
        params["access_key"] = api_key

    try:
        resp = await client.get(latest_path, params=params)
    except httpx.RequestError as exc:
        raise HTTPException(status_code=503, detail=f"Rate provider unreachable: {exc}")

    if resp.status_code != 200:
        raise HTTPException(status_code=502, detail=f"Rate provider error: {resp.status_code}")

    data = resp.json()

    if isinstance(data, dict):
        # Some providers (exchangeratesapi.io) include success flag and error details
        if data.get("success") is False:
            err = data.get("error") or {}
            msg = err.get("info") or err.get("type") or "Provider returned an error"
            raise HTTPException(status_code=502, detail=msg)
        rates = data.get("rates") or data.get("Rates")
        if isinstance(rates, dict) and target in rates:
            try:
                return float(rates[target])
            except (TypeError, ValueError):
                pass

    raise HTTPException(status_code=502, detail="Unexpected response from rate provider")
