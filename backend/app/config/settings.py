from functools import lru_cache
from typing import Literal

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=(".env", "../.env"),
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "MindCrime AI"
    app_env: str = "development"
    debug: bool = False

    backend_host: str = "0.0.0.0"
    backend_port: int = 8000
    frontend_url: str = "http://localhost:4200"
    cors_origins: str = "http://localhost:4200,http://127.0.0.1:4200,https://localhost,capacitor://localhost"

    # Leave empty for zero-config SQLite fallback in dev/test.
    database_url: str = ""
    redis_url: str = "redis://localhost:6379/0"

    # Supabase Auth (optional; local guest & email auth works without it)
    supabase_url: str = ""
    supabase_publishable_key: str = ""
    supabase_service_role_key: str = ""
    supabase_jwt_secret: str = ""

    jwt_secret: str = Field(
        default="mindcrime-local-dev-secret-change-in-production-32bytes",
        min_length=16,
    )
    jwt_algorithm: str = "HS256"
    jwt_issuer: str = ""
    jwt_audience: str = ""
    jwt_expire_minutes: int = 60 * 24 * 7

    # AI Provider settings — never hardcode deprecated model names
    ai_provider: Literal["mock", "gemini", "openai"] = "mock"
    gemini_api_key: str = ""
    gemini_chat_model: str = ""
    gemini_case_model: str = ""

    openai_api_key: str = ""
    openai_base_url: str = "https://api.openai.com/v1"
    openai_model: str = ""

    max_ai_retries: int = 3
    ai_request_timeout: int = 60
    max_question_length: int = 2000
    max_output_tokens: int = 1024
    daily_case_limit: int = 10
    ai_rate_limit_per_minute: int = 30

    # Feature flags
    enable_voice: bool = True
    enable_multiplayer: bool = False
    enable_image_generation: bool = False
    image_generation_provider: str = "local"  # local | google
    image_generation_model: str = ""
    max_mystery_generation_retries: int = 5
    mystery_similarity_threshold: float = 0.72
    enable_payments: bool = False
    enable_vector_memory: bool = False

    @property
    def effective_database_url(self) -> str:
        if self.database_url and self.database_url.strip():
            url = self.database_url.strip()
            if url.startswith("postgres://"):
                return url.replace("postgres://", "postgresql+asyncpg://", 1)
            if url.startswith("postgresql://") and "+asyncpg" not in url:
                return url.replace("postgresql://", "postgresql+asyncpg://", 1)
            return url
        return "sqlite+aiosqlite:///./mindcrime.db"

    @property
    def cors_origin_list(self) -> list[str]:
        origins = [o.strip() for o in self.cors_origins.split(",") if o.strip()]
        if self.frontend_url and self.frontend_url not in origins:
            origins.append(self.frontend_url)
        return origins


@lru_cache
def get_settings() -> Settings:
    return Settings()
