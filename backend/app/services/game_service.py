"""Game session orchestration, idempotent XP awards, and achievement unlocking."""

from fastapi import HTTPException, status
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.game_engine.rules import compute_rank
from app.models import (
    Achievement,
    AuditLog,
    Case,
    CharacterState,
    Conversation,
    DiscoveredEvidence,
    Evidence,
    GameSession,
    Suspect,
    User,
    UserAchievement,
    XPTransaction,
)


async def get_owned_session(db: AsyncSession, session_id: str, user: User) -> GameSession:
    result = await db.execute(select(GameSession).where(GameSession.id == session_id))
    sess = result.scalar_one_or_none()
    if not sess:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Investigation session not found.")
    if sess.user_id != user.id and user.role != "admin":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="You are not cleared to access this case file.")
    return sess


async def award_xp_idempotent(
    db: AsyncSession,
    *,
    user: User,
    session_id: str | None,
    amount: int,
    reason: str,
    idempotency_key: str,
) -> int:
    if amount <= 0:
        return 0
    existing = await db.execute(select(XPTransaction).where(XPTransaction.idempotency_key == idempotency_key))
    if existing.scalar_one_or_none():
        return 0
    db.add(
        XPTransaction(
            user_id=user.id,
            session_id=session_id,
            amount=amount,
            reason=reason,
            idempotency_key=idempotency_key,
        )
    )
    user.total_xp = (user.total_xp or 0) + amount
    rank, _, _, _ = compute_rank(user.total_xp)
    user.detective_rank = rank
    return amount


async def evaluate_and_unlock_achievements(
    db: AsyncSession,
    user: User,
    *,
    current_session: GameSession | None = None,
    current_case: Case | None = None,
    all_evidence_found: bool = False,
    contradiction_found: bool = False,
) -> list[Achievement]:
    unlocked_res = await db.execute(
        select(UserAchievement.achievement_id).where(UserAchievement.user_id == user.id)
    )
    already_unlocked = {row[0] for row in unlocked_res.all()}

    ach_res = await db.execute(select(Achievement))
    all_achs = list(ach_res.scalars().all())

    sessions_started = (
        await db.execute(select(func.count(GameSession.id)).where(GameSession.user_id == user.id))
    ).scalar() or 0
    cases_solved = (
        await db.execute(
            select(func.count(GameSession.id)).where(
                GameSession.user_id == user.id, GameSession.solved_correctly.is_(True)
            )
        )
    ).scalar() or 0
    interrogations = (
        await db.execute(
            select(func.count(Conversation.id))
            .join(GameSession, Conversation.session_id == GameSession.id)
            .where(GameSession.user_id == user.id, Conversation.sender == "player")
        )
    ).scalar() or 0

    newly_unlocked: list[Achievement] = []
    for ach in all_achs:
        if ach.id in already_unlocked:
            continue
        cond = ach.unlock_condition or {}
        ctype = cond.get("type")
        ok = False

        if ctype == "sessions_started":
            ok = sessions_started >= cond.get("min", 1)
        elif ctype == "cases_solved":
            ok = cases_solved >= cond.get("min", 1)
        elif ctype == "interrogations":
            ok = interrogations >= cond.get("min", 10)
        elif ctype == "score_min" and current_session and current_session.final_score is not None:
            ok = current_session.final_score >= cond.get("min", 95)
        elif ctype == "solved_no_hints" and current_session:
            ok = bool(current_session.solved_correctly and current_session.hints_used == 0)
        elif ctype == "all_evidence_found" and all_evidence_found:
            ok = True
        elif ctype == "contradiction_found" and contradiction_found:
            ok = True
        elif ctype == "category_solved" and current_session and current_case:
            ok = bool(current_session.solved_correctly and current_case.category == cond.get("category"))
        elif ctype == "difficulty_solved" and current_session:
            ok = bool(current_session.solved_correctly and current_session.difficulty == cond.get("difficulty"))
        elif ctype == "daily_solved" and current_session and current_case:
            ok = bool(current_session.solved_correctly and current_case.is_daily)

        if ok:
            db.add(UserAchievement(user_id=user.id, achievement_id=ach.id))
            await award_xp_idempotent(
                db,
                user=user,
                session_id=current_session.id if current_session else None,
                amount=ach.xp_reward,
                reason=f"Achievement unlocked: {ach.title}",
                idempotency_key=f"ach:{user.id}:{ach.id}",
            )
            newly_unlocked.append(ach)

    return newly_unlocked


async def record_audit(
    db: AsyncSession,
    *,
    user_id: str | None,
    action: str,
    resource_type: str = "",
    resource_id: str = "",
    details: dict | None = None,
) -> None:
    db.add(
        AuditLog(
            user_id=user_id,
            action=action,
            resource_type=resource_type,
            resource_id=resource_id,
            details=details or {},
        )
    )


async def ensure_initial_session_state(db: AsyncSession, sess: GameSession, case: Case) -> None:
    """Seed initial evidence discoveries and isolated character states for a new session."""
    ev_res = await db.execute(select(Evidence).where(Evidence.case_id == case.id, Evidence.is_initial.is_(True)))
    for ev in ev_res.scalars().all():
        db.add(DiscoveredEvidence(session_id=sess.id, evidence_id=ev.id, examined=True))

    sus_res = await db.execute(select(Suspect).where(Suspect.case_id == case.id))
    for s in sus_res.scalars().all():
        db.add(
            CharacterState(
                session_id=sess.id,
                suspect_id=s.id,
                trust_level=50,
                stress_level=20,
                emotion="guarded",
                expression="neutral",
            )
        )
    await db.flush()
