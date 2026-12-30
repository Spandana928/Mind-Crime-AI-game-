from collections.abc import AsyncGenerator

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.pool import NullPool, StaticPool

from app.config import get_settings

settings = get_settings()


class Base(DeclarativeBase):
    """Base declarative ORM model."""


def _build_engine(db_url: str):
    is_sqlite = db_url.startswith("sqlite")
    kwargs: dict = {
        "echo": False,
        "future": True,
    }
    if is_sqlite:
        kwargs["connect_args"] = {"check_same_thread": False}
        if ":memory:" in db_url:
            kwargs["poolclass"] = StaticPool
    else:
        connect_args: dict = {}
        if settings.database_ssl_required:
            connect_args["ssl"] = "require"
        if settings.is_supabase_pooler:
            # Required for Supabase PgBouncer transaction/session poolers
            connect_args["statement_cache_size"] = 0
            connect_args["prepared_statement_cache_size"] = 0
            kwargs["poolclass"] = NullPool
        else:
            kwargs["pool_pre_ping"] = True
            kwargs["pool_size"] = max(1, settings.db_pool_size)
            kwargs["max_overflow"] = max(0, settings.db_max_overflow)
            kwargs["pool_timeout"] = max(5, settings.db_pool_timeout)
            kwargs["pool_recycle"] = max(60, settings.db_pool_recycle)
        if connect_args:
            kwargs["connect_args"] = connect_args
    return create_async_engine(db_url, **kwargs)


engine = _build_engine(settings.effective_database_url)

AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autoflush=False,
)


async def get_db() -> AsyncGenerator[AsyncSession, None]:
    async with AsyncSessionLocal() as session:
        try:
            yield session
        except Exception:
            await session.rollback()
            raise


async def init_db() -> None:
    """Create tables if they do not exist (used in zero-config dev startup alongside Alembic)."""
    from app.models import entities  # noqa: F401

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
