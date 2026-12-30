from functools import lru_cache
from typing import Literal
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

from pydantic import Field, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

_INSECURE_JWT_PLACEHOLDERS = {
    "mindcrime-local-dev-secret-change-in-production-32bytes",
    "change-me-in-production-use-32-plus-random-bytes",
    "secret",
    "changeme",
}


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
    db_pool_size: int = 3
    db_max_overflow: int = 5
    db_pool_timeout: int = 30
    db_pool_recycle: int = 300
    redis_url: str = "redis://localhost:6379/0"

    # Supabase Auth & Storage (backend-only service-role key must NEVER be exposed to frontend)
    supabase_url: str = ""
    supabase_publishable_key: str = ""
    supabase_service_role_key: str = ""
    supabase_jwt_secret: str = ""
    supabase_storage_bucket: str = "mindcrime-assets"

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

    # Free-tier AI guardrails & quotas
    max_ai_retries: int = 2
    ai_request_timeout: int = 45
    max_question_length: int = 1000
    max_output_tokens: int = 768
    daily_case_limit: int = 5
    ai_rate_limit_per_minute: int = 12
    ai_global_rate_limit_per_minute: int = 30
    ai_global_daily_limit: int = 500
    ai_cache_ttl_seconds: int = 3600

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

    @model_validator(mode="after")
    def validate_production_security(self) -> "Settings":
        if self.app_env.lower() == "production":
            if not self.jwt_secret or len(self.jwt_secret) < 32 or self.jwt_secret in _INSECURE_JWT_PLACEHOLDERS:
                raise ValueError(
                    "In production (APP_ENV=production), JWT_SECRET must be a strong random string of at least 32 characters."
                )
            if self.debug:
                raise ValueError("DEBUG must be false when APP_ENV=production.")
        return self

    @property
    def is_production(self) -> bool:
        return self.app_env.lower() == "production"

    @property
    def effective_database_url(self) -> str:
        """Normalize DATABASE_URL for SQLAlchemy async drivers (SQLite dev or PostgreSQL/Supabase prod)."""
        if not self.database_url or not self.database_url.strip():
            return "sqlite+aiosqlite:///./mindcrime.db"

        url = self.database_url.strip()
        if url.startswith("postgres://"):
            url = url.replace("postgres://", "postgresql+asyncpg://", 1)
        elif url.startswith("postgresql://"):
            url = url.replace("postgresql://", "postgresql+asyncpg://", 1)
        elif url.startswith("postgresql+psycopg://"):
            url = url.replace("postgresql+psycopg://", "postgresql+asyncpg://", 1)
        elif url.startswith("postgresql+psycopg2://"):
            url = url.replace("postgresql+psycopg2://", "postgresql+asyncpg://", 1)

        # Strip query params not understood by asyncpg (e.g. sslmode, pgbouncer, channel_binding);
        # SSL and statement caching are configured cleanly via connect_args in database/session.py.
        if url.startswith("postgresql+asyncpg://"):
            parts = urlsplit(url)
            kept = [
                (k, v)
                for k, v in parse_qsl(parts.query, keep_blank_values=True)
                if k.lower() not in {"sslmode", "pgbouncer", "channel_binding"}
            ]
            url = urlunsplit((parts.scheme, parts.netloc, parts.path, urlencode(kept), parts.fragment))
        return url

    @property
    def database_ssl_required(self) -> bool:
        raw = (self.database_url or "").strip().lower()
        if not raw or raw.startswith("sqlite"):
            return False
        if "sslmode=disable" in raw or "localhost" in raw or "127.0.0.1" in raw or "@postgres:" in raw:
            return False
        return "supabase." in raw or "sslmode=require" in raw or self.is_production

    @property
    def is_supabase_pooler(self) -> bool:
        raw = (self.database_url or "").strip().lower()
        return "pooler.supabase.com" in raw or ":6543/" in raw or "pgbouncer=true" in raw

    @property
    def cors_origin_list(self) -> list[str]:
        origins = [o.strip() for o in self.cors_origins.split(",") if o.strip()]
        if self.frontend_url and self.frontend_url not in origins:
            origins.append(self.frontend_url)
        return origins


@lru_cache
def get_settings() -> Settings:
    return Settings()
