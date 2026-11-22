from functools import lru_cache
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="GATEWAY_", env_file=".env", extra="ignore")
    host: str = "127.0.0.1"
    port: int = Field(default=8000, ge=1, le=65535)
    storage_base_url: str = "http://127.0.0.1:8001"
    request_timeout_s: float = Field(default=2.0, gt=0)
    log_level: str = "INFO"


@lru_cache
def get_settings() -> Settings:
    return Settings()
