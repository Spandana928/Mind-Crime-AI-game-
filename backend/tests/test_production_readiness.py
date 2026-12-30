"""Unit & integration checks for production deployment readiness, Supabase URL handling, security, and Gemini free-tier guards."""

import asyncio

import pytest
from pydantic import ValidationError

from app.config.settings import Settings
from app.providers.base import AIQuotaExceededError
from app.providers.gemini_provider import GeminiAIProvider
from app.services.image_service import upload_public_asset_to_supabase
from app.utils.cache import BoundedTTLCache, rate_limiter


def test_production_rejects_default_or_short_jwt_secret():
    with pytest.raises(ValidationError):
        Settings(app_env="production", jwt_secret="short-secret-12345")
    with pytest.raises(ValidationError):
        Settings(app_env="production", jwt_secret="mindcrime-local-dev-secret-change-in-production-32bytes")
    with pytest.raises(ValidationError):
        Settings(app_env="production", jwt_secret="a" * 40, debug=True)

    valid = Settings(app_env="production", jwt_secret="x" * 40, debug=False)
    assert valid.is_production is True


def test_supabase_database_url_normalization_and_pooler_detection():
    s1 = Settings(database_url="postgres://user:pass@db.proj.supabase.co:5432/postgres?sslmode=require")
    assert s1.effective_database_url == "postgresql+asyncpg://user:pass@db.proj.supabase.co:5432/postgres"
    assert s1.database_ssl_required is True
    assert s1.is_supabase_pooler is False

    s2 = Settings(
        database_url="postgresql://postgres.proj:pass@aws-0-ap-south-1.pooler.supabase.com:6543/postgres?pgbouncer=true&sslmode=require"
    )
    assert s2.effective_database_url == "postgresql+asyncpg://postgres.proj:pass@aws-0-ap-south-1.pooler.supabase.com:6543/postgres"
    assert s2.database_ssl_required is True
    assert s2.is_supabase_pooler is True

    s3 = Settings(database_url="")
    assert s3.effective_database_url == "sqlite+aiosqlite:///./mindcrime.db"
    assert s3.database_ssl_required is False


def test_bounded_ttl_cache_eviction():
    cache = BoundedTTLCache(max_entries=2)
    cache.set("k1", "v1", ttl_seconds=60)
    cache.set("k2", "v2", ttl_seconds=60)
    assert cache.get("k1") == "v1"
    cache.set("k3", "v3", ttl_seconds=60)
    assert cache.get("k2") is None
    assert cache.get("k1") == "v1"
    assert cache.get("k3") == "v3"


def test_gemini_global_quota_raises_429_error():
    rate_limiter.reset("gemini:global:")
    cfg = Settings(
        ai_provider="gemini",
        gemini_api_key="test-key-not-real",
        gemini_chat_model="gemini-test-model",
        ai_global_rate_limit_per_minute=1,
        ai_global_daily_limit=10,
    )
    provider = GeminiAIProvider(cfg)
    provider._enforce_global_quota()
    with pytest.raises(AIQuotaExceededError):
        provider._enforce_global_quota()
    rate_limiter.reset("gemini:global:")


def test_supabase_storage_refuses_non_public_paths():
    with pytest.raises(ValueError):
        asyncio.run(upload_public_asset_to_supabase(object_path="solutions/secret.png", content=b"123"))
    with pytest.raises(ValueError):
        asyncio.run(upload_public_asset_to_supabase(object_path="scenes/../secret.png", content=b"123"))
