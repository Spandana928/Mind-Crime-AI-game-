"""Authentication, profile, statistics, and achievement endpoints."""

from collections import defaultdict

from fastapi import APIRouter, Depends, Header, HTTPException, status
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.game_engine.rules import compute_rank
from app.models import (
    Achievement,
    Case,
    Conversation,
    DiscoveredEvidence,
    GameSession,
    User,
    UserAchievement,
)
from app.schemas.api import (
    AchievementOut,
    AuthResponse,
    GuestAuthRequest,
    LoginRequest,
    RegisterRequest,
    UserOut,
    UserStatisticsOut,
    UserUpdate,
)
from app.security import create_access_token, get_current_user, hash_password, verify_password
from app.services.game_service import record_audit
from app.services.localization import (
    localize_achievement,
    localize_case_summary_fields,
    localize_rank,
    normalize_language,
)

router = APIRouter(tags=["Authentication & Profile"])


@router.post("/auth/guest", response_model=AuthResponse)
async def create_guest_session(payload: GuestAuthRequest, db: AsyncSession = Depends(get_db)):
    user = User(
        username=payload.username.strip() or "Detective Guest",
        is_guest=True,
        email_verified=False,
        preferred_language=payload.preferred_language,
        role="player",
    )
    db.add(user)
    await db.flush()
    await record_audit(db, user_id=user.id, action="guest_login", resource_type="user", resource_id=user.id)
    await db.commit()
    await db.refresh(user)
    token = create_access_token(user.id, role=user.role, is_guest=True)
    return AuthResponse(access_token=token, user=UserOut.model_validate(user))


@router.post("/auth/register", response_model=AuthResponse, status_code=status.HTTP_201_CREATED)
async def register_user(payload: RegisterRequest, db: AsyncSession = Depends(get_db)):
    existing = await db.execute(select(User).where(User.email == payload.email.lower()))
    if existing.scalar_one_or_none():
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="An account with this email already exists.",
        )
    user = User(
        email=payload.email.lower(),
        password_hash=hash_password(payload.password),
        username=payload.username.strip(),
        preferred_language=payload.preferred_language,
        is_guest=False,
        email_verified=False,
        role="player",
    )
    db.add(user)
    await db.flush()
    await record_audit(db, user_id=user.id, action="user_register", resource_type="user", resource_id=user.id)
    await db.commit()
    await db.refresh(user)
    token = create_access_token(user.id, role=user.role, is_guest=False)
    return AuthResponse(access_token=token, user=UserOut.model_validate(user))


@router.post("/auth/login", response_model=AuthResponse)
async def login_user(payload: LoginRequest, db: AsyncSession = Depends(get_db)):
    res = await db.execute(select(User).where(User.email == payload.email.lower()))
    user = res.scalar_one_or_none()
    if not user or not user.password_hash or not verify_password(payload.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password.",
        )
    await record_audit(db, user_id=user.id, action="user_login", resource_type="user", resource_id=user.id)
    await db.commit()
    token = create_access_token(user.id, role=user.role, is_guest=False)
    return AuthResponse(access_token=token, user=UserOut.model_validate(user))


@router.get("/users/me", response_model=UserOut)
async def get_me(user: User = Depends(get_current_user)):
    return UserOut.model_validate(user)


@router.patch("/users/me", response_model=UserOut)
async def update_me(
    payload: UserUpdate,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    for field, val in payload.model_dump(exclude_unset=True).items():
        setattr(user, field, val)
    await db.commit()
    await db.refresh(user)
    return UserOut.model_validate(user)


@router.delete("/users/me", status_code=status.HTTP_204_NO_CONTENT)
async def delete_me(
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    await db.delete(user)
    await db.commit()


@router.get("/users/me/statistics", response_model=UserStatisticsOut)
async def get_my_statistics(
    lang: str | None = None,
    accept_language: str | None = Header(default=None, alias="Accept-Language"),
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    resolved_lang = normalize_language(lang or accept_language, fallback=user.preferred_language or "en")
    sess_res = await db.execute(
        select(GameSession, Case)
        .join(Case, GameSession.case_id == Case.id)
        .where(GameSession.user_id == user.id)
        .order_by(GameSession.started_at.desc())
    )
    rows = sess_res.all()
    cases_played = len(rows)
    completed = [(s, c) for s, c in rows if s.status == "completed"]
    solved = [s for s, _ in completed if s.solved_correctly]
    failed = [s for s, _ in completed if not s.solved_correctly]
    active = [s for s, _ in rows if s.status in ("active", "paused")]

    accuracy = round(len(solved) / len(completed) * 100, 1) if completed else 0.0
    scores = [s.final_score for s, _ in completed if s.final_score is not None]
    avg_score = round(sum(scores) / len(scores), 1) if scores else 0.0

    total_ev = (
        await db.execute(
            select(func.count(DiscoveredEvidence.id))
            .join(GameSession, DiscoveredEvidence.session_id == GameSession.id)
            .where(GameSession.user_id == user.id)
        )
    ).scalar() or 0

    total_inter = (
        await db.execute(
            select(func.count(Conversation.id))
            .join(GameSession, Conversation.session_id == GameSession.id)
            .where(GameSession.user_id == user.id, Conversation.sender == "player")
        )
    ).scalar() or 0

    cat_counts: dict[str, int] = defaultdict(int)
    for _, c in rows:
        cat_counts[c.category] += 1

    current_rank, next_rank, next_xp, pct = compute_rank(user.total_xp)
    recent_scores = [
        {
            "title": localize_case_summary_fields(c.id, c.title, c.location, c.time_period, resolved_lang)["title"],
            "score": s.final_score or 0,
            "solved": bool(s.solved_correctly),
        }
        for s, c in completed[:6]
    ]

    return UserStatisticsOut(
        cases_played=cases_played,
        cases_solved=len(solved),
        cases_failed=len(failed),
        active_cases=len(active),
        accuracy_percentage=accuracy,
        average_score=avg_score,
        total_evidence_found=total_ev,
        total_interrogations=total_inter,
        total_xp=user.total_xp,
        detective_rank=localize_rank(current_rank, resolved_lang),
        next_rank=localize_rank(next_rank, resolved_lang),
        next_rank_xp=next_xp,
        rank_progress_pct=pct,
        recent_scores=list(reversed(recent_scores)),
        category_breakdown=[{"category": k, "count": v} for k, v in cat_counts.items()],
    )


@router.get("/users/me/achievements", response_model=list[AchievementOut])
async def get_my_achievements(
    lang: str | None = None,
    accept_language: str | None = Header(default=None, alias="Accept-Language"),
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    resolved_lang = normalize_language(lang or accept_language, fallback=user.preferred_language or "en")
    ach_res = await db.execute(select(Achievement).order_by(Achievement.xp_reward.asc()))
    all_achs = ach_res.scalars().all()
    u_res = await db.execute(select(UserAchievement).where(UserAchievement.user_id == user.id))
    earned = {ua.achievement_id: ua.unlocked_at for ua in u_res.scalars().all()}

    items: list[AchievementOut] = []
    for a in all_achs:
        title, desc = localize_achievement(a.id, a.title, a.description, resolved_lang)
        items.append(
            AchievementOut(
                id=a.id,
                title=title,
                description=desc,
                icon=a.icon,
                xp_reward=a.xp_reward,
                unlocked=a.id in earned,
                unlocked_at=earned.get(a.id),
            )
        )
    return items
