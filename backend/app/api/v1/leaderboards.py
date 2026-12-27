"""Leaderboards and protected Admin overview endpoints."""

from datetime import UTC, datetime, timedelta

from fastapi import APIRouter, Depends, Header
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.config import get_settings
from app.database import get_db
from app.models import AuditLog, Case, GameSession, User
from app.schemas.api import AdminOverviewOut, LeaderboardEntryOut
from app.security import require_admin
from app.services.localization import localize_rank, normalize_language

router = APIRouter(tags=["Leaderboards & Admin"])


async def _build_leaderboard(
    db: AsyncSession, *, since: datetime | None = None, limit: int = 20, language: str = "en"
) -> list[LeaderboardEntryOut]:
    users_res = await db.execute(select(User).order_by(User.total_xp.desc()).limit(limit))
    users = list(users_res.scalars().all())
    entries: list[LeaderboardEntryOut] = []

    for idx, u in enumerate(users, start=1):
        stmt = select(GameSession).where(GameSession.user_id == u.id, GameSession.status == "completed")
        if since:
            stmt = stmt.where(GameSession.completed_at >= since)
        sessions = list((await db.execute(stmt)).scalars().all())
        solved = [s for s in sessions if s.solved_correctly]
        best = max((s.final_score or 0 for s in sessions), default=0)
        avg_time = round(sum(s.elapsed_time_seconds for s in solved) / len(solved)) if solved else 0
        entries.append(
            LeaderboardEntryOut(
                rank=idx,
                user_id=u.id,
                username=u.username,
                avatar_url=u.avatar_url,
                detective_rank=localize_rank(u.detective_rank, language),
                total_xp=u.total_xp,
                cases_solved=len(solved),
                best_score=best,
                average_time_seconds=avg_time,
            )
        )
    return entries


@router.get("/leaderboards/global", response_model=list[LeaderboardEntryOut])
async def global_leaderboard(
    lang: str | None = None,
    accept_language: str | None = Header(default=None, alias="Accept-Language"),
    db: AsyncSession = Depends(get_db),
):
    return await _build_leaderboard(db, language=normalize_language(lang or accept_language))


@router.get("/leaderboards/weekly", response_model=list[LeaderboardEntryOut])
async def weekly_leaderboard(
    lang: str | None = None,
    accept_language: str | None = Header(default=None, alias="Accept-Language"),
    db: AsyncSession = Depends(get_db),
):
    return await _build_leaderboard(
        db, since=datetime.now(UTC) - timedelta(days=7), language=normalize_language(lang or accept_language)
    )


@router.get("/leaderboards/daily", response_model=list[LeaderboardEntryOut])
async def daily_leaderboard(
    lang: str | None = None,
    accept_language: str | None = Header(default=None, alias="Accept-Language"),
    db: AsyncSession = Depends(get_db),
):
    return await _build_leaderboard(
        db, since=datetime.now(UTC) - timedelta(days=1), language=normalize_language(lang or accept_language)
    )


@router.get("/admin/overview", response_model=AdminOverviewOut)
async def admin_overview(_admin: User = Depends(require_admin), db: AsyncSession = Depends(get_db)):
    settings = get_settings()
    total_users = (await db.execute(select(func.count(User.id)))).scalar() or 0
    total_cases = (await db.execute(select(func.count(Case.id)))).scalar() or 0
    total_sessions = (await db.execute(select(func.count(GameSession.id)))).scalar() or 0
    completed_sessions = (
        await db.execute(select(func.count(GameSession.id)).where(GameSession.status == "completed"))
    ).scalar() or 0
    solved_sessions = (
        await db.execute(select(func.count(GameSession.id)).where(GameSession.solved_correctly.is_(True)))
    ).scalar() or 0
    logs = (
        await db.execute(select(AuditLog).order_by(AuditLog.created_at.desc()).limit(25))
    ).scalars().all()

    return AdminOverviewOut(
        total_users=total_users,
        total_cases=total_cases,
        total_sessions=total_sessions,
        completed_sessions=completed_sessions,
        solved_sessions=solved_sessions,
        ai_provider=settings.ai_provider,
        feature_flags={
            "voice": settings.enable_voice,
            "multiplayer": settings.enable_multiplayer,
            "image_generation": settings.enable_image_generation,
            "payments": settings.enable_payments,
            "vector_memory": settings.enable_vector_memory,
        },
        recent_audit_logs=[
            {
                "id": entry.id,
                "user_id": entry.user_id,
                "action": entry.action,
                "resource_type": entry.resource_type,
                "resource_id": entry.resource_id,
                "created_at": entry.created_at.isoformat() if entry.created_at else None,
            }
            for entry in logs
        ],
    )
