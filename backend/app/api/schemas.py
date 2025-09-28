from pydantic import BaseModel, Field
from typing import Literal


class ConvertResponse(BaseModel):
    base: Literal["USD", "EUR", "GBP", "ZAR"] = Field(..., description="Base currency")
    target: Literal["USD", "EUR", "GBP", "ZAR"] = Field(..., description="Target currency")
    rate: float = Field(..., description="Amount of target for 1 unit of base")
