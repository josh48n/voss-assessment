from typing import Optional
import os


class Settings:
    def __init__(self) -> None:
        self.EXCHANGE_API_BASE: str = os.getenv("EXCHANGE_API_BASE", "https://api.exchangerate.host")
        self.EXCHANGE_API_KEY: Optional[str] = os.getenv("EXCHANGE_API_KEY")


settings = Settings()
