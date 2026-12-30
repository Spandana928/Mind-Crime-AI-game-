"""MindCrime AI — FastAPI Application Entrypoint."""

from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from sqlalchemy import text

from app.api.v1 import api_router
from app.config import get_settings
from app.database import AsyncSessionLocal, init_db
from app.game_engine.seed import seed_initial_data
from app.middleware import RequestContextMiddleware, SecurityHeadersMiddleware
from app.providers.base import AIProviderError, AIQuotaExceededError, AITimeoutError
from app.utils.logging import configure_logging, get_logger

settings = get_settings()
configure_logging(debug=settings.debug)
logger = get_logger("mindcrime.main")


@asynccontextmanager
async def lifespan(_app: FastAPI):
    logger.info("startup_begin", app=settings.app_name, ai_provider=settings.ai_provider)
    await init_db()
    async with AsyncSessionLocal() as db:
        await seed_initial_data(db)
    logger.info("startup_complete")
    yield
    logger.info("shutdown_complete")


app = FastAPI(
    title="MindCrime AI API",
    description="Server-authoritative detective investigation engine powered by FastAPI & LangGraph.",
    version="1.0.0",
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc",
)

app.add_middleware(SecurityHeadersMiddleware)
app.add_middleware(RequestContextMiddleware)
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origin_list,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
    allow_headers=["*"],
)


@app.exception_handler(AIQuotaExceededError)
async def ai_quota_exception_handler(_request: Request, exc: AIQuotaExceededError):
    return JSONResponse(status_code=429, content={"detail": str(exc), "code": "ai_quota_exceeded"})


@app.exception_handler(AITimeoutError)
async def ai_timeout_exception_handler(_request: Request, exc: AITimeoutError):
    return JSONResponse(status_code=503, content={"detail": str(exc), "code": "ai_timeout"})


@app.exception_handler(AIProviderError)
async def ai_provider_exception_handler(_request: Request, exc: AIProviderError):
    return JSONResponse(status_code=503, content={"detail": str(exc), "code": "ai_unavailable"})


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.error(
        "unhandled_error",
        path=request.url.path,
        request_id=getattr(request.state, "request_id", None),
        error=str(exc),
    )
    return JSONResponse(
        status_code=500,
        content={
            "detail": "Connection to headquarters interrupted. Your saved investigation progress remains safe."
        },
    )


@app.get("/health", tags=["System"])
async def health():
    return {
        "status": "ok",
        "service": settings.app_name,
        "env": settings.app_env,
        "ai_provider": settings.ai_provider,
        "mock_mode": settings.ai_provider == "mock",
    }


@app.get("/ready", tags=["System"])
async def ready():
    async with AsyncSessionLocal() as db:
        await db.execute(text("SELECT 1"))
    return {"status": "ready", "database": "connected", "ai_provider": settings.ai_provider}


app.include_router(api_router, prefix="/api/v1")
