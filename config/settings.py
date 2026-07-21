"""
Application settings and configuration management.

Settings are loaded from environment variables (and a local .env file in
development). Every other module that needs configuration should depend on
`get_settings()` rather than reading `os.environ` directly, so configuration
stays centralized, typed, and easily testable.
"""

from functools import lru_cache
from pathlib import Path
from typing import Literal

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Central application configuration.

    Values are read from environment variables first, falling back to a
    `.env` file in the project root, and finally to the defaults declared
    below. See `.env.example` for the full list of supported variables.
    """

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # --- Application ---
    app_name: str = Field(default="AI Video Platform")
    app_env: Literal["development", "staging", "production"] = Field(default="development")
    debug: bool = Field(default=True)
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"] = Field(default="INFO")

    # --- API server ---
    api_host: str = Field(default="0.0.0.0")
    api_port: int = Field(default=8000)
    api_prefix: str = Field(default="/api/v1")

    # --- Storage ---
    storage_backend: Literal["local"] = Field(default="local")
    local_storage_path: Path = Field(default=Path("./storage/local"))

    # --- Model providers ---
    # Left unset until a real provider is registered against the model
    # registry (see models/registry.py). Adding a provider later is a
    # config change here, not a code change anywhere else.
    llm_provider: str | None = Field(default=None)
    image_gen_provider: str | None = Field(default=None)
    video_gen_provider: str | None = Field(default=None)
    tts_provider: str | None = Field(default=None)

    @property
    def is_production(self) -> bool:
        return self.app_env == "production"


@lru_cache
def get_settings() -> Settings:
    """Return a cached Settings instance.

    `lru_cache` means the environment/.env file is read once per process
    and every part of the app shares the same settings object.
    """
    return Settings()
