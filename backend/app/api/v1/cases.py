"""Cases & Daily Challenge endpoints (strictly public briefings, localized to player language, NEVER hidden solutions)."""

from datetime import date

from fastapi import APIRouter, Depends, Header, HTTPException, status
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.config import get_settings
from app.database import get_db
from app.game_engine.seed import persist_case_definition
from app.models import Case, CrimeScene, DailyChallenge, Evidence, GameSession, Suspect, User
from app.providers import get_ai_provider
from app.schemas.api import (
    CaseBriefingOut,
    CaseGenerateRequest,
    CaseSummaryOut,
    DailyChallengeOut,
)
from app.security import get_current_user, get_optional_user
from app.services.game_service import record_audit
from app.services.image_service import get_or_cache_scene_asset
from app.services.localization import (
    localize_briefing_dict,
    localize_case_summary_fields,
    normalize_language,
)
from app.services.serializers import serialize_briefing
from app.services.uniqueness_service import (
    load_existing_summaries_and_patterns,
    record_case_fingerprint,
)
from app.utils.cache import rate_limiter
from app.workflows import run_case_generation_workflow

router = APIRouter(tags=["Cases"])


async def _load_case_briefing(db: AsyncSession, case: Case, language: str = "en") -> dict:
    suspects = list((await db.execute(select(Suspect).where(Suspect.case_id == case.id))).scalars().all())
    evidence = list((await db.execute(select(Evidence).where(Evidence.case_id == case.id))).scalars().all())
    scenes = list((await db.execute(select(CrimeScene).where(CrimeScene.case_id == case.id))).scalars().all())
    raw = serialize_briefing(case, suspects, evidence, scenes)
    return localize_briefing_dict(raw, language)


@router.get("/cases", response_model=list[CaseSummaryOut])
async def list_cases(
    category: str | None = None,
    difficulty: str | None = None,
    lang: str | None = None,
    accept_language: str | None = Header(default=None, alias="Accept-Language"),
    user: User | None = Depends(get_optional_user),
    db: AsyncSession = Depends(get_db),
):
    resolved_lang = normalize_language(lang or accept_language, fallback=user.preferred_language if user else "en")
    stmt = select(Case).where(Case.generation_status == "ready")
    if category:
        stmt = stmt.where(Case.category == category)
    if difficulty:
        stmt = stmt.where(Case.difficulty == difficulty)
    stmt = stmt.order_by(Case.is_curated.desc(), Case.created_at.desc())
    cases = list((await db.execute(stmt)).scalars().all())

    results: list[CaseSummaryOut] = []
    for c in cases:
        s_cnt = (await db.execute(select(func.count(Suspect.id)).where(Suspect.case_id == c.id))).scalar() or 0
        e_cnt = (await db.execute(select(func.count(Evidence.id)).where(Evidence.case_id == c.id))).scalar() or 0
        sc_cnt = (await db.execute(select(func.count(CrimeScene.id)).where(CrimeScene.case_id == c.id))).scalar() or 0
        loc = localize_case_summary_fields(c.id, c.title, c.location, c.time_period, resolved_lang)
        results.append(
            CaseSummaryOut(
                id=c.id,
                case_number=c.case_number,
                title=loc["title"],
                category=c.category,
                difficulty=c.difficulty,
                location=loc["location"],
                time_period=loc["time_period"],
                is_curated=c.is_curated,
                is_daily=c.is_daily,
                is_mock_generated=c.is_mock_generated,
                suspect_count=s_cnt,
                evidence_count=e_cnt,
                scene_count=sc_cnt,
                created_at=c.created_at,
            )
        )
    return results


@router.get("/cases/{case_id}/briefing", response_model=CaseBriefingOut)
async def get_case_briefing(
    case_id: str,
    lang: str | None = None,
    accept_language: str | None = Header(default=None, alias="Accept-Language"),
    user: User | None = Depends(get_optional_user),
    db: AsyncSession = Depends(get_db),
):
    resolved_lang = normalize_language(lang or accept_language, fallback=user.preferred_language if user else "en")
    res = await db.execute(select(Case).where(Case.id == case_id))
    case = res.scalar_one_or_none()
    if not case:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Case file not found.")
    return await _load_case_briefing(db, case, resolved_lang)


@router.post("/cases/generate", response_model=CaseBriefingOut, status_code=status.HTTP_201_CREATED)
async def generate_case(
    payload: CaseGenerateRequest,
    accept_language: str | None = Header(default=None, alias="Accept-Language"),
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    settings = get_settings()
    if not rate_limiter.allow(f"case_gen:{user.id}", limit=settings.daily_case_limit, window_seconds=3600):
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail="Case generation quota reached. Please continue an active case or wait before generating another.",
        )

    resolved_lang = normalize_language(payload.language or accept_language, fallback=user.preferred_language or "en")
    default_suspects = {"rookie": 3, "detective": 4, "expert": 5, "legendary": 5}.get(payload.difficulty, 4)
    summaries, patterns, fingerprints = await load_existing_summaries_and_patterns(db, category=payload.category)
    provider = get_ai_provider()
    try:
        case_data = await run_case_generation_workflow(
            provider,
            {
                "category": payload.category,
                "difficulty": payload.difficulty,
                "language": resolved_lang,
                "location": payload.location or "",
                "theme": payload.theme or "",
                "time_period": payload.time_period,
                "suspect_count": payload.suspect_count or default_suspects,
                "story_preferences": payload.story_preferences or "",
                "existing_mystery_summaries": summaries,
                "existing_story_patterns": patterns,
                "existing_fingerprints": fingerprints,
            },
        )
    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(exc),
        ) from exc

    if payload.title:
        case_data["title"] = payload.title

    case_obj = await persist_case_definition(db, case_data, created_by=user.id)
    await record_case_fingerprint(db, case_obj.id, case_data)
    for sc in case_data.get("scenes", []):
        await get_or_cache_scene_asset(
            db,
            case_id=case_obj.id,
            scene_id=sc["id"],
            theme=sc.get("theme", "mansion_study"),
            background_asset=sc.get("background_asset", ""),
        )
    await record_audit(
        db,
        user_id=user.id,
        action="case_generated",
        resource_type="case",
        resource_id=case_obj.id,
        details={"provider": provider.name, "difficulty": payload.difficulty, "category": payload.category, "language": resolved_lang},
    )
    await db.commit()
    return await _load_case_briefing(db, case_obj, resolved_lang)


@router.get("/daily-challenge", response_model=DailyChallengeOut)
async def get_daily_challenge(
    lang: str | None = None,
    accept_language: str | None = Header(default=None, alias="Accept-Language"),
    user: User | None = Depends(get_optional_user),
    db: AsyncSession = Depends(get_db),
):
    resolved_lang = normalize_language(lang or accept_language, fallback=user.preferred_language if user else "en")
    today = date.today()
    dc_res = await db.execute(select(DailyChallenge).where(DailyChallenge.challenge_date == today))
    dc = dc_res.scalar_one_or_none()
    if not dc:
        case_res = await db.execute(select(Case).where(Case.is_curated.is_(True)).limit(1))
        case = case_res.scalar_one_or_none()
        if not case:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No daily challenge available.")
    else:
        case = (await db.execute(select(Case).where(Case.id == dc.case_id))).scalar_one()

    completed_by_user = False
    if user:
        done = await db.execute(
            select(GameSession).where(
                GameSession.user_id == user.id,
                GameSession.case_id == case.id,
                GameSession.status == "completed",
            )
        )
        completed_by_user = done.scalar_one_or_none() is not None

    return DailyChallengeOut(
        challenge_date=today,
        case=await _load_case_briefing(db, case, resolved_lang),
        completed_by_user=completed_by_user,
    )
