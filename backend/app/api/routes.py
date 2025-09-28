from typing import Literal

from fastapi import APIRouter, Query, Request

from backend.app.core.config import settings
from backend.app.services.rates import validate_currencies, fetch_rate
from backend.app.api.schemas import ConvertResponse

router = APIRouter(prefix="/api", tags=["rates"])


@router.get("/convert", response_model=ConvertResponse)
async def convert(
    request: Request,
    base: Literal["USD", "EUR", "GBP", "ZAR"] = Query(..., description="Base currency"),
    target: Literal["USD", "EUR", "GBP", "ZAR"] = Query("ZAR", description="Target currency"),
):
    validate_currencies(base, target)

    rate = await fetch_rate(
        client=request.app.state.http,
        latest_path=request.app.state.latest_path,
        base=base,
        target=target,
        api_key=settings.EXCHANGE_API_KEY,
    )
    return ConvertResponse(base=base, target=target, rate=rate)
