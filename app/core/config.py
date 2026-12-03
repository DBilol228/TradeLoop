from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import SecretStr
from pydantic import AnyHttpUrl, Field
from typing import Literal

class Settings(BaseSettings):
    DB_HOST: str
    DB_PORT: int = 5432
    DB_NAME: str
    DB_USER: str
    DB_PASSWORD: str

    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    GROQ_API_KEY: SecretStr | None = None
    GROQ_MODEL: str = "qwen/qwen3.8-27b"
    GROQ_VISION_MODEL: str = "qwen/qwen3.8-27b"
    # Optional JSON: {"model-id": {"input": USD_per_million, "output": USD_per_million}}
    AI_MODEL_PRICES: dict[str, dict[str, float]] = Field(default_factory=lambda: {
        "qwen/qwen3.8-27b": {"input": 0.80, "output": 4.00}
    })
    APP_BASE_URL: AnyHttpUrl = "http://127.0.0.1:8000"
    EMAIL_DELIVERY: Literal["local", "smtp"] = "local"
    SMTP_HOST: str = ""
    SMTP_PORT: int = Field(default=587, ge=1, le=65535)
    SMTP_USER: str = ""
    SMTP_PASSWORD: SecretStr | None = None
    SMTP_FROM: str = "TradeLoop <noreply@tradeloop.local>"
    SMTP_SECURITY: Literal["starttls", "ssl"] = "starttls"
    EMAIL_VERIFICATION_EXPIRE_HOURS: int = Field(default=24, ge=1, le=72)
    PASSWORD_RESET_EXPIRE_MINUTES: int = Field(default=30, ge=1, le=60)

    model_config = SettingsConfigDict(
        env_file=Path(__file__).resolve().parents[2] / ".env",
        env_file_encoding="utf-8",
        hide_input_in_errors=True
    )

settings = Settings()
