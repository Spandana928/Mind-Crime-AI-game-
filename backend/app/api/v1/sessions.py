"""Game sessions, scenes, evidence discovery, interrogation (REST + SSE), tools, accusation, results.

All player-visible responses honor the requested language (?lang= / Accept-Language / session.language)
without altering canonical case facts, culprits, timelines, IDs, or saved progress.
"""

import asyncio
import json
from datetime import UTC, datetime

from fastapi import APIRouter, Depends, Header, HTTPException, status
from fastapi.responses import StreamingResponse
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.agents import ContradictionDetectorAgent, EvaluationAgent, HintAgent, MemoryManagerAgent
from app.config import get_settings
from app.database import get_db
from app.game_engine.rules import get_difficulty_rules
from app.game_engine.scoring import calculate_score
from app.models import (
    Accusation,
    Achievement,
    Case,
    CaseSolution,
    CharacterMemory,
    CharacterState,
    Conversation,
    CrimeScene,
    DiscoveredEvidence,
    Evidence,
    EvidenceBoardEdge,
    EvidenceBoardNode,
    GameSession,
    InvestigationNote,
    PlayerTimelineEvent,
    Suspect,
    User,
)
from app.providers import get_ai_provider
from app.schemas.api import (
    AccusationRequest,
    AchievementOut,
    ContradictionOut,
    ConversationMessageOut,
    CrimeSceneOut,
    DiscoverEvidenceRequest,
    EvidenceBoardDTO,
    EvidenceNoteUpdate,
    EvidencePublicOut,
    HintRequest,
    HintResponseOut,
    InterrogationRequest,
    InterrogationResponseOut,
    NotesPayload,
    PresentEvidenceRequest,
    ResultsOut,
    ScoreBreakdownOut,
    SessionCreateRequest,
    SessionLanguageUpdate,
    SessionOut,
    SuspectPublicOut,
    TimelinePayload,
)
from app.security import get_current_user, sanitize_text
from app.services.game_service import (
    award_xp_idempotent,
    ensure_initial_session_state,
    evaluate_and_unlock_achievements,
    get_owned_session,
    record_audit,
)
from app.services.localization import (
    localize_achievement,
    localize_case_summary_fields,
    localize_contradiction_dict,
    localize_evaluation_feedback,
    localize_evidence_dict,
    localize_hint_text,
    localize_rank,
    localize_scene_dict,
    localize_solution_dict,
    localize_suspect_dict,
    normalize_language,
    translate_conversation_history,
)
from app.services.serializers import (
    serialize_evidence_public,
    serialize_scene_public,
    serialize_session,
    serialize_suspect_public,
)
from app.utils.cache import rate_limiter
from app.workflows import run_interrogation_workflow

router = APIRouter(tags=["Investigation Sessions"])


def _resolve_session_lang(lang: str | None, accept_language: str | None, sess: GameSession) -> str:
    if lang:
        return normalize_language(lang, fallback=sess.language or "en")
    if accept_language:
        return normalize_language(accept_language, fallback=sess.language or "en")
    return normalize_language(sess.language, fallback="en")


async def _session_summary(db: AsyncSession, sess: GameSession, language: str | None = None) -> dict:
    resolved_lang = normalize_language(language or sess.language)
    case = (await db.execute(select(Case).where(Case.id == sess.case_id))).scalar_one()
    disc_cnt = (
        await db.execute(select(func.count(DiscoveredEvidence.id)).where(DiscoveredEvidence.session_id == sess.id))
    ).scalar() or 0
    total_ev = (await db.execute(select(func.count(Evidence.id)).where(Evidence.case_id == case.id))).scalar() or 0
    inter_cnt = (
        await db.execute(
            select(func.count(func.distinct(Conversation.suspect_id))).where(
                Conversation.session_id == sess.id, Conversation.sender == "player"
            )
        )
    ).scalar() or 0
    total_sus = (await db.execute(select(func.count(Suspect.id)).where(Suspect.case_id == case.id))).scalar() or 0
    raw = serialize_session(
        sess,
        case,
        discovered_count=disc_cnt,
        total_evidence_count=total_ev,
        interrogated_count=inter_cnt,
        total_suspects_count=total_sus,
    )
    loc = localize_case_summary_fields(case.id, case.title, case.location, case.time_period, resolved_lang)
    raw["case_title"] = loc["title"]
    if raw.get("detective_grade"):
        raw["detective_grade"] = localize_rank(raw["detective_grade"], resolved_lang)
    return raw


@router.post("/sessions", response_model=SessionOut, status_code=status.HTTP_201_CREATED)
async def create_session(
    payload: SessionCreateRequest,
    accept_language: str | None = Header(default=None, alias="Accept-Language"),
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    case = (await db.execute(select(Case).where(Case.id == payload.case_id))).scalar_one_or_none()
    if not case:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Case file not found.")

    difficulty = payload.difficulty or case.difficulty
    diff_rules = get_difficulty_rules(difficulty)
    max_hints = int(diff_rules["max_hints"])
    resolved_lang = normalize_language(payload.language or accept_language, fallback=user.preferred_language or "en")

    sess = GameSession(
        user_id=user.id,
        case_id=case.id,
        difficulty=difficulty,
        language=resolved_lang,
        max_hints=max_hints,
        status="active",
    )
    db.add(sess)
    await db.flush()
    await ensure_initial_session_state(db, sess, case)
    await evaluate_and_unlock_achievements(db, user, current_session=sess, current_case=case)
    await record_audit(db, user_id=user.id, action="session_start", resource_type="session", resource_id=sess.id)
    await db.commit()
    await db.refresh(sess)
    return await _session_summary(db, sess, resolved_lang)


@router.get("/sessions", response_model=list[SessionOut])
async def list_sessions(
    lang: str | None = None,
    accept_language: str | None = Header(default=None, alias="Accept-Language"),
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    resolved = normalize_language(lang or accept_language, fallback=user.preferred_language or "en")
    res = await db.execute(
        select(GameSession).where(GameSession.user_id == user.id).order_by(GameSession.updated_at.desc())
    )
    sessions = res.scalars().all()
    return [await _session_summary(db, s, resolved) for s in sessions]


@router.get("/sessions/{session_id}", response_model=SessionOut)
async def get_session(
    session_id: str,
    lang: str | None = None,
    accept_language: str | None = Header(default=None, alias="Accept-Language"),
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    sess = await get_owned_session(db, session_id, user)
    return await _session_summary(db, sess, _resolve_session_lang(lang, accept_language, sess))


@router.patch("/sessions/{session_id}/language", response_model=SessionOut)
async def update_session_language(
    session_id: str,
    payload: SessionLanguageUpdate,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Switch active investigation language without restarting, losing progress, or altering case facts."""
    sess = await get_owned_session(db, session_id, user)
    new_lang = normalize_language(payload.language)
    sess.language = new_lang
    await db.commit()
    await db.refresh(sess)
    return await _session_summary(db, sess, new_lang)


@router.post("/sessions/{session_id}/pause", response_model=SessionOut)
async def pause_session(session_id: str, user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    sess = await get_owned_session(db, session_id, user)
    if sess.status == "active":
        sess.status = "paused"
        await db.commit()
    return await _session_summary(db, sess)


@router.post("/sessions/{session_id}/resume", response_model=SessionOut)
async def resume_session(session_id: str, user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    sess = await get_owned_session(db, session_id, user)
    if sess.status == "paused":
        sess.status = "active"
        await db.commit()
    return await _session_summary(db, sess)


@router.post("/sessions/{session_id}/abandon", response_model=SessionOut)
async def abandon_session(session_id: str, user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    sess = await get_owned_session(db, session_id, user)
    if sess.status in ("active", "paused"):
        sess.status = "abandoned"
        sess.completed_at = datetime.now(UTC)
        await db.commit()
    return await _session_summary(db, sess)


# --- Suspects & Interrogation ---


@router.get("/sessions/{session_id}/suspects", response_model=list[SuspectPublicOut])
async def list_session_suspects(
    session_id: str,
    lang: str | None = None,
    accept_language: str | None = Header(default=None, alias="Accept-Language"),
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    sess = await get_owned_session(db, session_id, user)
    resolved_lang = _resolve_session_lang(lang, accept_language, sess)
    suspects = list((await db.execute(select(Suspect).where(Suspect.case_id == sess.case_id))).scalars().all())
    states = {
        cs.suspect_id: cs
        for cs in (await db.execute(select(CharacterState).where(CharacterState.session_id == sess.id))).scalars().all()
    }
    return [localize_suspect_dict(sess.case_id, serialize_suspect_public(s, states.get(s.id)), resolved_lang) for s in suspects]


@router.get("/sessions/{session_id}/suspects/{suspect_id}", response_model=SuspectPublicOut)
async def get_session_suspect(
    session_id: str,
    suspect_id: str,
    lang: str | None = None,
    accept_language: str | None = Header(default=None, alias="Accept-Language"),
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    sess = await get_owned_session(db, session_id, user)
    resolved_lang = _resolve_session_lang(lang, accept_language, sess)
    suspect = (
        await db.execute(select(Suspect).where(Suspect.case_id == sess.case_id, Suspect.id == suspect_id))
    ).scalar_one_or_none()
    if not suspect:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Suspect not found in this case.")
    state = (
        await db.execute(
            select(CharacterState).where(CharacterState.session_id == sess.id, CharacterState.suspect_id == suspect.id)
        )
    ).scalar_one_or_none()
    conv_res = await db.execute(
        select(Conversation.message).where(
            Conversation.session_id == sess.id,
            Conversation.suspect_id == suspect.id,
            Conversation.sender == "suspect",
        )
    )
    revealed = [row[0] for row in conv_res.all()][-5:]
    return localize_suspect_dict(sess.case_id, serialize_suspect_public(suspect, state, revealed), resolved_lang)


@router.get("/sessions/{session_id}/conversations/{suspect_id}", response_model=list[ConversationMessageOut])
async def get_conversation(
    session_id: str,
    suspect_id: str,
    lang: str | None = None,
    accept_language: str | None = Header(default=None, alias="Accept-Language"),
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    sess = await get_owned_session(db, session_id, user)
    resolved_lang = _resolve_session_lang(lang, accept_language, sess)
    res = await db.execute(
        select(Conversation)
        .where(Conversation.session_id == sess.id, Conversation.suspect_id == suspect_id)
        .order_by(Conversation.created_at.asc())
    )
    msgs = list(res.scalars().all())
    if not msgs:
        return []

    suspect = (
        await db.execute(select(Suspect).where(Suspect.case_id == sess.case_id, Suspect.id == suspect_id))
    ).scalar_one_or_none()
    ev_rows = (await db.execute(select(Evidence).where(Evidence.case_id == sess.case_id))).scalars().all()
    ev_map = {e.id: {"id": e.id, "title": e.title, "description": e.description} for e in ev_rows}
    sus_dict = (
        {
            "id": suspect.id,
            "name": suspect.name,
            "public_profile": suspect.public_profile or {},
            "private_character_data": suspect.private_character_data or {},
        }
        if suspect
        else {"id": suspect_id, "name": "Suspect", "private_character_data": {}}
    )
    translated = await translate_conversation_history(
        db,
        session_id=sess.id,
        messages=msgs,
        suspect=sus_dict,
        evidence_map=ev_map,
        target_language=resolved_lang,
    )
    return [ConversationMessageOut(**item) for item in translated]


async def _execute_interrogation_turn(
    db: AsyncSession,
    *,
    sess: GameSession,
    user: User,
    suspect_id: str,
    question: str,
    language: str,
    evidence_id: str | None = None,
) -> InterrogationResponseOut:
    settings = get_settings()
    if sess.status not in ("active", "paused"):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="This investigation has already been finalized.",
        )
    if not rate_limiter.allow(f"inter:{user.id}", limit=settings.ai_rate_limit_per_minute, window_seconds=60):
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail="Interrogation rate limit reached. Pause briefly and try again.",
        )

    resolved_lang = normalize_language(language, fallback=sess.language or "en")
    if sess.language != resolved_lang:
        sess.language = resolved_lang

    suspect = (
        await db.execute(select(Suspect).where(Suspect.case_id == sess.case_id, Suspect.id == suspect_id))
    ).scalar_one_or_none()
    if not suspect:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Suspect not found.")

    evidence_item = None
    if evidence_id:
        disc = (
            await db.execute(
                select(DiscoveredEvidence).where(
                    DiscoveredEvidence.session_id == sess.id, DiscoveredEvidence.evidence_id == evidence_id
                )
            )
        ).scalar_one_or_none()
        if not disc:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You cannot present evidence you have not discovered yet.",
            )
        ev_obj = (await db.execute(select(Evidence).where(Evidence.id == evidence_id))).scalar_one()
        ev_loc = localize_evidence_dict(
            sess.case_id, {"id": ev_obj.id, "title": ev_obj.title, "description": ev_obj.description}, resolved_lang
        )
        evidence_item = ev_loc

    clean_q = sanitize_text(question, max_length=settings.max_question_length)
    if not clean_q:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Please enter a valid question.")

    state = (
        await db.execute(
            select(CharacterState).where(CharacterState.session_id == sess.id, CharacterState.suspect_id == suspect.id)
        )
    ).scalar_one_or_none()
    if not state:
        state = CharacterState(session_id=sess.id, suspect_id=suspect.id)
        db.add(state)
        await db.flush()

    hist_res = await db.execute(
        select(Conversation)
        .where(Conversation.session_id == sess.id, Conversation.suspect_id == suspect.id)
        .order_by(Conversation.created_at.asc())
    )
    history = [{"sender": m.sender, "message": m.message} for m in hist_res.scalars().all()]
    trimmed_history = MemoryManagerAgent.trim_history(history)

    provider = get_ai_provider()
    ai_resp, updated_state_dict = await run_interrogation_workflow(
        provider,
        {
            "suspect": {
                "id": suspect.id,
                "name": suspect.name,
                "occupation": suspect.occupation,
                "personality": suspect.personality,
                "speaking_style": suspect.speaking_style,
                "background": suspect.background,
                "relationship_to_victim": suspect.relationship_to_victim,
                "public_profile": suspect.public_profile or {},
                "private_character_data": suspect.private_character_data or {},
            },
            "question": clean_q,
            "evidence_item": evidence_item,
            "character_state": {
                "trust_level": state.trust_level,
                "stress_level": state.stress_level,
                "emotion": state.emotion,
                "expression": state.expression,
            },
            "conversation_history": trimmed_history,
            "language": resolved_lang,
        },
    )

    player_msg = Conversation(
        session_id=sess.id,
        suspect_id=suspect.id,
        sender="player",
        message=clean_q,
        presented_evidence_id=evidence_id,
    )
    suspect_msg = Conversation(
        session_id=sess.id,
        suspect_id=suspect.id,
        sender="suspect",
        message=ai_resp["dialogue"],
        emotion=ai_resp["emotion"],
        expression=ai_resp["expression"],
        presented_evidence_id=evidence_id,
        referenced_fact_ids=ai_resp.get("referenced_fact_ids", []),
    )
    db.add_all([player_msg, suspect_msg])

    # Persist strictly isolated character memory
    db.add(
        CharacterMemory(
            session_id=sess.id,
            suspect_id=suspect.id,
            memory_type="evidence" if evidence_item else "statement",
            memory_content=MemoryManagerAgent.summarize_turn(
                "suspect", ai_resp["dialogue"], evidence_item["title"] if evidence_item else None
            ),
        )
    )

    state.trust_level = updated_state_dict["trust_level"]
    state.stress_level = updated_state_dict["stress_level"]
    state.emotion = updated_state_dict["emotion"]
    state.expression = updated_state_dict["expression"]
    state.interrogation_count = (state.interrogation_count or 0) + 1
    if evidence_id and evidence_id not in (state.presented_evidence_ids or []):
        state.presented_evidence_ids = [*(state.presented_evidence_ids or []), evidence_id]
    new_disclosed = set(state.disclosed_fact_ids or []) | set(ai_resp.get("disclosed_fact_ids", []))
    state.disclosed_fact_ids = list(new_disclosed)

    # Check proven contradiction unlocked by this evidence presentation
    detected_contradiction = None
    if evidence_id:
        sol = (await db.execute(select(CaseSolution).where(CaseSolution.case_id == sess.case_id))).scalar_one_or_none()
        if sol:
            for c in sol.contradictions or []:
                if c.get("suspect_id") == suspect.id and c.get("evidence_id") == evidence_id:
                    detected_contradiction = localize_contradiction_dict(sess.case_id, c, resolved_lang)
                    await evaluate_and_unlock_achievements(db, user, current_session=sess, contradiction_found=True)
                    break

    await evaluate_and_unlock_achievements(db, user, current_session=sess)
    await db.commit()
    await db.refresh(player_msg)
    await db.refresh(suspect_msg)

    return InterrogationResponseOut(
        player_message=ConversationMessageOut.model_validate(player_msg, from_attributes=True),
        suspect_message=ConversationMessageOut.model_validate(suspect_msg, from_attributes=True),
        character_state={
            "trust_level": state.trust_level,
            "stress_level": state.stress_level,
            "emotion": state.emotion,
            "expression": state.expression,
            "interrogation_count": state.interrogation_count,
        },
        detected_contradiction=detected_contradiction,
        ai_mode=provider.name,
    )


@router.post("/sessions/{session_id}/interrogations", response_model=InterrogationResponseOut)
async def interrogate_suspect(
    session_id: str,
    payload: InterrogationRequest,
    lang: str | None = None,
    accept_language: str | None = Header(default=None, alias="Accept-Language"),
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    sess = await get_owned_session(db, session_id, user)
    resolved_lang = _resolve_session_lang(lang, accept_language, sess)
    return await _execute_interrogation_turn(
        db,
        sess=sess,
        user=user,
        suspect_id=payload.suspect_id,
        question=payload.question,
        language=resolved_lang,
        evidence_id=payload.evidence_id,
    )


@router.post("/sessions/{session_id}/interrogations/stream")
async def interrogate_suspect_stream(
    session_id: str,
    payload: InterrogationRequest,
    lang: str | None = None,
    accept_language: str | None = Header(default=None, alias="Accept-Language"),
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """SSE streaming endpoint for real-time typewriter suspect responses in the selected language."""
    sess = await get_owned_session(db, session_id, user)
    resolved_lang = _resolve_session_lang(lang, accept_language, sess)
    turn = await _execute_interrogation_turn(
        db,
        sess=sess,
        user=user,
        suspect_id=payload.suspect_id,
        question=payload.question,
        language=resolved_lang,
        evidence_id=payload.evidence_id,
    )

    async def event_gen():
        words = turn.suspect_message.message.split(" ")
        for i, word in enumerate(words):
            chunk = word if i == 0 else " " + word
            yield f"data: {json.dumps({'type': 'token', 'text': chunk}, ensure_ascii=False)}\n\n"
            await asyncio.sleep(0.025)
        yield f"data: {json.dumps({'type': 'done', 'payload': turn.model_dump(mode='json')}, ensure_ascii=False)}\n\n"

    return StreamingResponse(event_gen(), media_type="text/event-stream")


@router.post("/sessions/{session_id}/present-evidence", response_model=InterrogationResponseOut)
async def present_evidence(
    session_id: str,
    payload: PresentEvidenceRequest,
    lang: str | None = None,
    accept_language: str | None = Header(default=None, alias="Accept-Language"),
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    sess = await get_owned_session(db, session_id, user)
    resolved_lang = _resolve_session_lang(lang, accept_language, sess)
    ev = (await db.execute(select(Evidence).where(Evidence.id == payload.evidence_id))).scalar_one_or_none()
    ev_title = (
        localize_evidence_dict(sess.case_id, {"id": ev.id, "title": ev.title}, resolved_lang)["title"]
        if ev
        else "evidence"
    )
    default_q = {
        "en": f"How do you explain {ev_title}?",
        "hi": f"आप {ev_title} के बारे में क्या कहेंगे?",
        "kn": f"{ev_title} ಬಗ್ಗೆ ನೀವು ಏನು ಹೇಳುತ್ತೀರಿ?",
    }[resolved_lang]
    return await _execute_interrogation_turn(
        db,
        sess=sess,
        user=user,
        suspect_id=payload.suspect_id,
        question=payload.question or default_q,
        language=resolved_lang,
        evidence_id=payload.evidence_id,
    )


# --- Crime Scenes & Evidence ---


@router.get("/sessions/{session_id}/scenes", response_model=list[CrimeSceneOut])
async def list_scenes(
    session_id: str,
    lang: str | None = None,
    accept_language: str | None = Header(default=None, alias="Accept-Language"),
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    sess = await get_owned_session(db, session_id, user)
    resolved_lang = _resolve_session_lang(lang, accept_language, sess)
    scenes = list((await db.execute(select(CrimeScene).where(CrimeScene.case_id == sess.case_id))).scalars().all())
    disc_ids = {
        r[0]
        for r in (
            await db.execute(select(DiscoveredEvidence.evidence_id).where(DiscoveredEvidence.session_id == sess.id))
        ).all()
    }
    return [localize_scene_dict(sess.case_id, serialize_scene_public(sc, disc_ids), resolved_lang) for sc in scenes]


@router.get("/sessions/{session_id}/scenes/{scene_id}", response_model=CrimeSceneOut)
async def get_scene(
    session_id: str,
    scene_id: str,
    lang: str | None = None,
    accept_language: str | None = Header(default=None, alias="Accept-Language"),
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    sess = await get_owned_session(db, session_id, user)
    resolved_lang = _resolve_session_lang(lang, accept_language, sess)
    sc = (
        await db.execute(select(CrimeScene).where(CrimeScene.case_id == sess.case_id, CrimeScene.id == scene_id))
    ).scalar_one_or_none()
    if not sc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Scene not found.")
    disc_ids = {
        r[0]
        for r in (
            await db.execute(select(DiscoveredEvidence.evidence_id).where(DiscoveredEvidence.session_id == sess.id))
        ).all()
    }
    return localize_scene_dict(sess.case_id, serialize_scene_public(sc, disc_ids), resolved_lang)


@router.post("/sessions/{session_id}/evidence/discover", response_model=EvidencePublicOut)
async def discover_evidence(
    session_id: str,
    payload: DiscoverEvidenceRequest,
    lang: str | None = None,
    accept_language: str | None = Header(default=None, alias="Accept-Language"),
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    sess = await get_owned_session(db, session_id, user)
    resolved_lang = _resolve_session_lang(lang, accept_language, sess)
    ev = (
        await db.execute(
            select(Evidence).where(Evidence.case_id == sess.case_id, Evidence.id == payload.evidence_id)
        )
    ).scalar_one_or_none()
    if not ev:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Evidence item not valid for this case.")

    disc = (
        await db.execute(
            select(DiscoveredEvidence).where(
                DiscoveredEvidence.session_id == sess.id, DiscoveredEvidence.evidence_id == ev.id
            )
        )
    ).scalar_one_or_none()
    if not disc:
        disc = DiscoveredEvidence(session_id=sess.id, evidence_id=ev.id, examined=True)
        db.add(disc)
        await db.flush()

    total_ev = (await db.execute(select(func.count(Evidence.id)).where(Evidence.case_id == sess.case_id))).scalar() or 0
    disc_cnt = (
        await db.execute(select(func.count(DiscoveredEvidence.id)).where(DiscoveredEvidence.session_id == sess.id))
    ).scalar() or 0
    if disc_cnt >= total_ev and total_ev > 0:
        await evaluate_and_unlock_achievements(db, user, current_session=sess, all_evidence_found=True)

    await db.commit()
    await db.refresh(disc)
    return localize_evidence_dict(sess.case_id, serialize_evidence_public(ev, disc), resolved_lang)


@router.get("/sessions/{session_id}/evidence", response_model=list[EvidencePublicOut])
async def list_evidence(
    session_id: str,
    lang: str | None = None,
    accept_language: str | None = Header(default=None, alias="Accept-Language"),
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    sess = await get_owned_session(db, session_id, user)
    resolved_lang = _resolve_session_lang(lang, accept_language, sess)
    ev_items = list((await db.execute(select(Evidence).where(Evidence.case_id == sess.case_id))).scalars().all())
    disc_map = {
        d.evidence_id: d
        for d in (
            await db.execute(select(DiscoveredEvidence).where(DiscoveredEvidence.session_id == sess.id))
        ).scalars().all()
    }
    return [localize_evidence_dict(sess.case_id, serialize_evidence_public(ev, disc_map.get(ev.id)), resolved_lang) for ev in ev_items]


@router.get("/sessions/{session_id}/evidence/{evidence_id}", response_model=EvidencePublicOut)
async def get_evidence_item(
    session_id: str,
    evidence_id: str,
    lang: str | None = None,
    accept_language: str | None = Header(default=None, alias="Accept-Language"),
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    sess = await get_owned_session(db, session_id, user)
    resolved_lang = _resolve_session_lang(lang, accept_language, sess)
    ev = (
        await db.execute(select(Evidence).where(Evidence.case_id == sess.case_id, Evidence.id == evidence_id))
    ).scalar_one_or_none()
    if not ev:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Evidence item not found.")
    disc = (
        await db.execute(
            select(DiscoveredEvidence).where(
                DiscoveredEvidence.session_id == sess.id, DiscoveredEvidence.evidence_id == ev.id
            )
        )
    ).scalar_one_or_none()
    return localize_evidence_dict(sess.case_id, serialize_evidence_public(ev, disc), resolved_lang)


@router.patch("/sessions/{session_id}/evidence/{evidence_id}/note", response_model=EvidencePublicOut)
async def update_evidence_note(
    session_id: str,
    evidence_id: str,
    payload: EvidenceNoteUpdate,
    lang: str | None = None,
    accept_language: str | None = Header(default=None, alias="Accept-Language"),
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    sess = await get_owned_session(db, session_id, user)
    resolved_lang = _resolve_session_lang(lang, accept_language, sess)
    disc = (
        await db.execute(
            select(DiscoveredEvidence).where(
                DiscoveredEvidence.session_id == sess.id, DiscoveredEvidence.evidence_id == evidence_id
            )
        )
    ).scalar_one_or_none()
    if not disc:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Discover this evidence item first.")
    disc.player_note = sanitize_text(payload.player_note, 2000)
    await db.commit()
    ev = (await db.execute(select(Evidence).where(Evidence.id == evidence_id))).scalar_one()
    return localize_evidence_dict(sess.case_id, serialize_evidence_public(ev, disc), resolved_lang)


# --- Board, Notes, Timeline, Contradictions, Hints ---


@router.get("/sessions/{session_id}/board", response_model=EvidenceBoardDTO)
async def get_board(
    session_id: str,
    lang: str | None = None,
    accept_language: str | None = Header(default=None, alias="Accept-Language"),
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    sess = await get_owned_session(db, session_id, user)
    resolved_lang = _resolve_session_lang(lang, accept_language, sess)
    nodes = list(
        (await db.execute(select(EvidenceBoardNode).where(EvidenceBoardNode.session_id == sess.id))).scalars().all()
    )
    edges = list(
        (await db.execute(select(EvidenceBoardEdge).where(EvidenceBoardEdge.session_id == sess.id))).scalars().all()
    )

    if not nodes:
        suspects = list((await db.execute(select(Suspect).where(Suspect.case_id == sess.case_id))).scalars().all())
        disc_res = await db.execute(
            select(Evidence)
            .join(DiscoveredEvidence, Evidence.id == DiscoveredEvidence.evidence_id)
            .where(DiscoveredEvidence.session_id == sess.id)
        )
        disc_ev = list(disc_res.scalars().all())

        for idx, s in enumerate(suspects):
            n = EvidenceBoardNode(
                session_id=sess.id,
                entity_id=s.id,
                label=s.name,
                node_type=s.role_type,
                is_confirmed=True,
                position_x=140 + idx * 220,
                position_y=120,
            )
            db.add(n)
            nodes.append(n)
        for idx, e in enumerate(disc_ev):
            n = EvidenceBoardNode(
                session_id=sess.id,
                entity_id=e.id,
                label=e.title,
                node_type="evidence",
                is_confirmed=True,
                position_x=160 + (idx % 4) * 230,
                position_y=340 + (idx // 4) * 140,
            )
            db.add(n)
            nodes.append(n)
        await db.commit()

    # Localize display labels for evidence nodes on the fly without touching persisted canonical board positions
    out_nodes = []
    for n in nodes:
        label = n.label
        if n.node_type == "evidence":
            label = localize_evidence_dict(sess.case_id, {"id": n.entity_id, "title": n.label}, resolved_lang)["title"]
        out_nodes.append(
            {
                "id": n.id,
                "entity_id": n.entity_id,
                "label": label,
                "node_type": n.node_type,
                "annotation": n.annotation,
                "is_confirmed": n.is_confirmed,
                "position_x": n.position_x,
                "position_y": n.position_y,
            }
        )

    return EvidenceBoardDTO(
        nodes=out_nodes,
        edges=[
            {
                "id": e.id,
                "source_node_id": e.source_node_id,
                "target_node_id": e.target_node_id,
                "connection_type": e.connection_type,
                "label": e.label,
                "is_player_theory": e.is_player_theory,
            }
            for e in edges
        ],
    )


@router.put("/sessions/{session_id}/board", response_model=EvidenceBoardDTO)
async def save_board(
    session_id: str,
    payload: EvidenceBoardDTO,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    sess = await get_owned_session(db, session_id, user)
    for old_edge in (
        await db.execute(select(EvidenceBoardEdge).where(EvidenceBoardEdge.session_id == sess.id))
    ).scalars().all():
        await db.delete(old_edge)
    for old_node in (
        await db.execute(select(EvidenceBoardNode).where(EvidenceBoardNode.session_id == sess.id))
    ).scalars().all():
        await db.delete(old_node)
    await db.flush()

    created_nodes = []
    for n in payload.nodes:
        obj = EvidenceBoardNode(
            id=n.id or None,
            session_id=sess.id,
            entity_id=n.entity_id,
            label=sanitize_text(n.label, 160),
            node_type=n.node_type,
            annotation=sanitize_text(n.annotation, 1000),
            is_confirmed=n.is_confirmed,
            position_x=n.position_x,
            position_y=n.position_y,
        )
        db.add(obj)
        created_nodes.append(obj)

    created_edges = []
    for e in payload.edges:
        obj = EvidenceBoardEdge(
            id=e.id or None,
            session_id=sess.id,
            source_node_id=e.source_node_id,
            target_node_id=e.target_node_id,
            connection_type=e.connection_type,
            label=sanitize_text(e.label, 120),
            is_player_theory=e.is_player_theory,
        )
        db.add(obj)
        created_edges.append(obj)

    await db.commit()
    return EvidenceBoardDTO(
        nodes=[
            {
                "id": n.id,
                "entity_id": n.entity_id,
                "label": n.label,
                "node_type": n.node_type,
                "annotation": n.annotation,
                "is_confirmed": n.is_confirmed,
                "position_x": n.position_x,
                "position_y": n.position_y,
            }
            for n in created_nodes
        ],
        edges=[
            {
                "id": e.id,
                "source_node_id": e.source_node_id,
                "target_node_id": e.target_node_id,
                "connection_type": e.connection_type,
                "label": e.label,
                "is_player_theory": e.is_player_theory,
            }
            for e in created_edges
        ],
    )


@router.get("/sessions/{session_id}/notes", response_model=NotesPayload)
async def get_notes(session_id: str, user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    sess = await get_owned_session(db, session_id, user)
    res = await db.execute(
        select(InvestigationNote)
        .where(InvestigationNote.session_id == sess.id, InvestigationNote.user_id == user.id)
        .order_by(InvestigationNote.is_pinned.desc(), InvestigationNote.updated_at.desc())
    )
    notes = res.scalars().all()
    return NotesPayload(
        notes=[
            {
                "id": n.id,
                "title": n.title,
                "category": n.category,
                "content": n.content,
                "linked_evidence_ids": n.linked_evidence_ids or [],
                "linked_suspect_ids": n.linked_suspect_ids or [],
                "is_pinned": n.is_pinned,
                "updated_at": n.updated_at,
            }
            for n in notes
        ]
    )


@router.put("/sessions/{session_id}/notes", response_model=NotesPayload)
async def save_notes(
    session_id: str,
    payload: NotesPayload,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    sess = await get_owned_session(db, session_id, user)
    existing = (
        await db.execute(
            select(InvestigationNote).where(InvestigationNote.session_id == sess.id, InvestigationNote.user_id == user.id)
        )
    ).scalars().all()
    for item in existing:
        await db.delete(item)
    await db.flush()

    saved = []
    for n in payload.notes:
        obj = InvestigationNote(
            session_id=sess.id,
            user_id=user.id,
            title=sanitize_text(n.title, 160),
            category=n.category,
            content=sanitize_text(n.content, 10000),
            linked_evidence_ids=n.linked_evidence_ids,
            linked_suspect_ids=n.linked_suspect_ids,
            is_pinned=n.is_pinned,
        )
        db.add(obj)
        saved.append(obj)
    await db.commit()
    return NotesPayload(
        notes=[
            {
                "id": n.id,
                "title": n.title,
                "category": n.category,
                "content": n.content,
                "linked_evidence_ids": n.linked_evidence_ids or [],
                "linked_suspect_ids": n.linked_suspect_ids or [],
                "is_pinned": n.is_pinned,
                "updated_at": n.updated_at,
            }
            for n in saved
        ]
    )


@router.get("/sessions/{session_id}/timeline", response_model=TimelinePayload)
async def get_timeline(session_id: str, user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    sess = await get_owned_session(db, session_id, user)
    res = await db.execute(
        select(PlayerTimelineEvent)
        .where(PlayerTimelineEvent.session_id == sess.id)
        .order_by(PlayerTimelineEvent.sort_order.asc())
    )
    return TimelinePayload(
        events=[
            {
                "id": e.id,
                "event_time": e.event_time,
                "sort_order": e.sort_order,
                "event_description": e.event_description,
                "suspect_ids": e.suspect_ids or [],
                "evidence_references": e.evidence_references or [],
                "status": e.status,
            }
            for e in res.scalars().all()
        ]
    )


@router.put("/sessions/{session_id}/timeline", response_model=TimelinePayload)
async def save_timeline(
    session_id: str,
    payload: TimelinePayload,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    sess = await get_owned_session(db, session_id, user)
    for old in (
        await db.execute(select(PlayerTimelineEvent).where(PlayerTimelineEvent.session_id == sess.id))
    ).scalars().all():
        await db.delete(old)
    await db.flush()

    saved = []
    for idx, ev in enumerate(payload.events):
        obj = PlayerTimelineEvent(
            session_id=sess.id,
            event_time=sanitize_text(ev.event_time, 40),
            sort_order=idx,
            event_description=sanitize_text(ev.event_description, 1000),
            suspect_ids=ev.suspect_ids,
            evidence_references=ev.evidence_references,
            status=ev.status,
        )
        db.add(obj)
        saved.append(obj)
    await db.commit()
    return TimelinePayload(
        events=[
            {
                "id": e.id,
                "event_time": e.event_time,
                "sort_order": e.sort_order,
                "event_description": e.event_description,
                "suspect_ids": e.suspect_ids or [],
                "evidence_references": e.evidence_references or [],
                "status": e.status,
            }
            for e in saved
        ]
    )


@router.post("/sessions/{session_id}/contradictions/analyze", response_model=list[ContradictionOut])
async def analyze_contradictions(
    session_id: str,
    lang: str | None = None,
    accept_language: str | None = Header(default=None, alias="Accept-Language"),
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    sess = await get_owned_session(db, session_id, user)
    resolved_lang = _resolve_session_lang(lang, accept_language, sess)
    sol = (await db.execute(select(CaseSolution).where(CaseSolution.case_id == sess.case_id))).scalar_one_or_none()
    if not sol:
        return []
    disc_ids = {
        r[0]
        for r in (
            await db.execute(select(DiscoveredEvidence.evidence_id).where(DiscoveredEvidence.session_id == sess.id))
        ).all()
    }
    inter_ids = {
        r[0]
        for r in (
            await db.execute(
                select(func.distinct(Conversation.suspect_id)).where(
                    Conversation.session_id == sess.id, Conversation.sender == "player"
                )
            )
        ).all()
    }
    raw = ContradictionDetectorAgent.analyze(
        defined_contradictions=sol.contradictions or [],
        discovered_evidence_ids=disc_ids,
        interrogated_suspect_ids=inter_ids,
    )
    return [localize_contradiction_dict(sess.case_id, item, resolved_lang) for item in raw]


@router.post("/sessions/{session_id}/hints", response_model=HintResponseOut)
async def request_hint(
    session_id: str,
    payload: HintRequest,
    lang: str | None = None,
    accept_language: str | None = Header(default=None, alias="Accept-Language"),
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    sess = await get_owned_session(db, session_id, user)
    resolved_lang = _resolve_session_lang(lang, accept_language, sess)
    if sess.status not in ("active", "paused"):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Hints are unavailable on closed cases.")
    if sess.max_hints == 0:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Hints are disabled on Legendary difficulty.",
        )
    if sess.max_hints > 0 and sess.hints_used >= sess.max_hints:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You have used all available hints for this difficulty.",
        )

    sol = (await db.execute(select(CaseSolution).where(CaseSolution.case_id == sess.case_id))).scalar_one_or_none()
    disc_ids = {
        r[0]
        for r in (
            await db.execute(select(DiscoveredEvidence.evidence_id).where(DiscoveredEvidence.session_id == sess.id))
        ).all()
    }
    next_level = payload.requested_level or min(3, sess.hints_used + 1)
    selected = HintAgent.select_hint(
        sol.hint_ladder if sol else [],
        requested_level=next_level,
        discovered_evidence_ids=disc_ids,
    )
    sess.hints_used += 1
    await db.commit()

    remaining = None if sess.max_hints < 0 else max(0, sess.max_hints - sess.hints_used)
    return HintResponseOut(
        hint_level=selected["hint_level"],
        hint_text=localize_hint_text(sess.case_id, selected["hint_level"], selected["hint_text"], resolved_lang),
        hints_used=sess.hints_used,
        max_hints=sess.max_hints,
        hints_remaining=remaining,
        related_evidence_ids=selected.get("related_evidence_ids", []),
    )


# --- Final Accusation, Results, Protected Solution ---


@router.post("/sessions/{session_id}/accusation", response_model=ResultsOut)
async def submit_accusation(
    session_id: str,
    payload: AccusationRequest,
    lang: str | None = None,
    accept_language: str | None = Header(default=None, alias="Accept-Language"),
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    sess = await get_owned_session(db, session_id, user)
    resolved_lang = _resolve_session_lang(lang, accept_language, sess)
    if sess.status == "completed":
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Final accusation already submitted for this investigation.",
        )

    existing_acc = (
        await db.execute(select(Accusation).where(Accusation.session_id == sess.id))
    ).scalar_one_or_none()
    if existing_acc:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Final accusation already recorded.")

    case = (await db.execute(select(Case).where(Case.id == sess.case_id))).scalar_one()
    sol = (await db.execute(select(CaseSolution).where(CaseSolution.case_id == case.id))).scalar_one()

    disc_ids = {
        r[0]
        for r in (
            await db.execute(select(DiscoveredEvidence.evidence_id).where(DiscoveredEvidence.session_id == sess.id))
        ).all()
    }
    valid_submitted_ids = [eid for eid in payload.evidence_ids if eid in disc_ids]

    accused = (
        await db.execute(
            select(Suspect).where(Suspect.case_id == case.id, Suspect.id == payload.accused_suspect_id)
        )
    ).scalar_one_or_none()
    if not accused:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Accused suspect is invalid for this case.")

    timeline_events = [
        {"event_time": t.event_time, "event_description": t.event_description}
        for t in (
            await db.execute(select(PlayerTimelineEvent).where(PlayerTimelineEvent.session_id == sess.id))
        ).scalars().all()
    ]

    score_data = calculate_score(
        accused_suspect_id=payload.accused_suspect_id,
        culprit_id=sol.culprit_id,
        player_motive=payload.motive,
        actual_motive=sol.motive,
        motive_keywords=sol.motive_keywords or [],
        submitted_evidence_ids=valid_submitted_ids,
        discovered_evidence_ids=disc_ids,
        required_evidence_ids=sol.required_evidence_ids or [],
        reasoning_text=payload.reasoning,
        reconstructed_summary=payload.reconstructed_summary,
        player_timeline_events=timeline_events,
        authoritative_timeline=sol.authoritative_timeline or [],
        hints_used=sess.hints_used,
        difficulty=sess.difficulty,
    )

    culprit = (await db.execute(select(Suspect).where(Suspect.id == sol.culprit_id))).scalar_one()
    matched_req = len(set(valid_submitted_ids) & set(sol.required_evidence_ids or []))
    eval_agent = EvaluationAgent(get_ai_provider())
    feedback = await eval_agent.generate_feedback(
        solved_correctly=score_data["solved_correctly"],
        actual_culprit=culprit.name,
        actual_motive=sol.motive,
        player_motive=payload.motive,
        player_reasoning=payload.reasoning,
        evidence_matched=matched_req,
        evidence_required=len(sol.required_evidence_ids or []),
        language=resolved_lang,
    )

    accusation = Accusation(
        session_id=sess.id,
        accused_suspect_id=payload.accused_suspect_id,
        motive=sanitize_text(payload.motive, 300),
        evidence_ids=valid_submitted_ids,
        reasoning=sanitize_text(payload.reasoning, 3000),
        reconstructed_summary=sanitize_text(payload.reconstructed_summary, 2000),
        confidence=payload.confidence,
    )
    db.add(accusation)

    now = datetime.now(UTC)
    sess.status = "completed"
    sess.completed_at = now
    started = sess.started_at
    if started.tzinfo is None:
        started = started.replace(tzinfo=UTC)
    sess.elapsed_time_seconds = max(1, int((now - started).total_seconds()))
    sess.final_score = score_data["final_score"]
    sess.detective_grade = score_data["detective_grade"]
    sess.solved_correctly = score_data["solved_correctly"]

    base_xp_awarded = await award_xp_idempotent(
        db,
        user=user,
        session_id=sess.id,
        amount=score_data["base_xp"],
        reason=f"Closed case: {case.title}",
        idempotency_key=f"session_close:{sess.id}",
    )

    total_ev_count = (await db.execute(select(func.count(Evidence.id)).where(Evidence.case_id == case.id))).scalar() or 0
    newly_unlocked = await evaluate_and_unlock_achievements(
        db,
        user,
        current_session=sess,
        current_case=case,
        all_evidence_found=len(disc_ids) >= total_ev_count and total_ev_count > 0,
    )
    ach_xp = sum(a.xp_reward for a in newly_unlocked)
    sess.xp_earned = base_xp_awarded + ach_xp
    sess.evaluation_feedback = {
        "reasoning_feedback": feedback,
        "matched_req": matched_req,
        "required_total": len(sol.required_evidence_ids or []),
        "score_breakdown": {**score_data, "achievement_bonus_xp": ach_xp, "total_xp": sess.xp_earned},
        "achievement_ids": [a.id for a in newly_unlocked],
    }

    await record_audit(
        db,
        user_id=user.id,
        action="accusation_submitted",
        resource_type="session",
        resource_id=sess.id,
        details={"score": sess.final_score, "solved": sess.solved_correctly},
    )
    await db.commit()
    return await get_results(session_id, resolved_lang, None, user, db)


@router.get("/sessions/{session_id}/results", response_model=ResultsOut)
async def get_results(
    session_id: str,
    lang: str | None = None,
    accept_language: str | None = Header(default=None, alias="Accept-Language"),
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    sess = await get_owned_session(db, session_id, user)
    resolved_lang = _resolve_session_lang(lang, accept_language, sess)
    if sess.status not in ("completed", "abandoned"):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Results and solution remain locked until the investigation is submitted or abandoned.",
        )

    case = (await db.execute(select(Case).where(Case.id == sess.case_id))).scalar_one()
    sol = (await db.execute(select(CaseSolution).where(CaseSolution.case_id == case.id))).scalar_one()
    acc = (await db.execute(select(Accusation).where(Accusation.session_id == sess.id))).scalar_one_or_none()
    culprit = (await db.execute(select(Suspect).where(Suspect.id == sol.culprit_id))).scalar_one()
    accused = (
        (await db.execute(select(Suspect).where(Suspect.id == acc.accused_suspect_id))).scalar_one_or_none()
        if acc
        else None
    )

    ev_items = {e.id: e for e in (await db.execute(select(Evidence).where(Evidence.case_id == case.id))).scalars().all()}
    disc_ids = {
        r[0]
        for r in (
            await db.execute(select(DiscoveredEvidence.evidence_id).where(DiscoveredEvidence.session_id == sess.id))
        ).all()
    }
    req_list = [
        {
            "id": eid,
            "title": localize_evidence_dict(case.id, {"id": eid, "title": ev_items[eid].title}, resolved_lang)["title"],
            "category": ev_items[eid].category,
            "discovered": eid in disc_ids,
        }
        for eid in (sol.required_evidence_ids or [])
        if eid in ev_items
    ]
    missed_list = [item for item in req_list if not item["discovered"]]

    loc_case = localize_case_summary_fields(case.id, case.title, case.location, case.time_period, resolved_lang)
    loc_sol = localize_solution_dict(
        case.id,
        {
            "motive": sol.motive,
            "explanation": sol.explanation,
            "authoritative_timeline": sol.authoritative_timeline or [],
        },
        resolved_lang,
    )
    loc_culprit = localize_suspect_dict(
        case.id, {"id": culprit.id, "name": culprit.name, "occupation": culprit.occupation}, resolved_lang
    )
    loc_accused = (
        localize_suspect_dict(
            case.id, {"id": accused.id, "name": accused.name, "occupation": accused.occupation}, resolved_lang
        )
        if accused
        else {}
    )

    fb = sess.evaluation_feedback or {}
    sb = fb.get("score_breakdown", {})
    score_breakdown = ScoreBreakdownOut(
        culprit_score=sb.get("culprit_score", 0),
        motive_score=sb.get("motive_score", 0),
        evidence_score=sb.get("evidence_score", 0),
        reasoning_score=sb.get("reasoning_score", 0),
        timeline_score=sb.get("timeline_score", 0),
        hint_penalty=sb.get("hint_penalty", 0),
        final_score=sess.final_score or 0,
        detective_grade=localize_rank(sess.detective_grade or "Rookie", resolved_lang),
        difficulty_multiplier=sb.get("difficulty_multiplier", 1.0),
        base_xp=sb.get("base_xp", 0),
        achievement_bonus_xp=sb.get("achievement_bonus_xp", 0),
        total_xp=sess.xp_earned or 0,
    )

    # Localize feedback cleanly for the currently selected language (even if switched AFTER solving!)
    matched_req = int(fb.get("matched_req", len([r for r in req_list if r["discovered"]])))
    req_total = int(fb.get("required_total", len(req_list)))
    localized_feedback = (
        localize_evaluation_feedback(
            solved_correctly=bool(sess.solved_correctly),
            culprit_name=culprit.name,
            evidence_matched=matched_req,
            evidence_required=req_total,
            language=resolved_lang,
        )
        if get_ai_provider().name == "mock"
        else fb.get("reasoning_feedback", "Investigation closed.")
    )

    ach_rows = (
        await db.execute(select(Achievement).where(Achievement.id.in_(fb.get("achievement_ids", []))))
    ).scalars().all() if fb.get("achievement_ids") else []
    ach_map = {a.id: a for a in ach_rows}
    ach_out = []
    for aid in fb.get("achievement_ids", []):
        row = ach_map.get(aid)
        raw_t = row.title if row else aid.replace("_", " ").title()
        raw_d = row.description if row else ""
        t, d = localize_achievement(aid, raw_t, raw_d, resolved_lang)
        ach_out.append(AchievementOut(id=aid, title=t, description=d, icon="award", xp_reward=row.xp_reward if row else 0, unlocked=True))

    return ResultsOut(
        session_id=sess.id,
        case_id=case.id,
        case_title=loc_case["title"],
        solved_correctly=bool(sess.solved_correctly),
        status=sess.status,
        accused_suspect=loc_accused,
        actual_culprit=loc_culprit,
        player_motive=acc.motive if acc else "",
        actual_motive=loc_sol["motive"],
        explanation=loc_sol["explanation"],
        required_evidence=req_list,
        missed_evidence=missed_list,
        authoritative_timeline=loc_sol["authoritative_timeline"],
        contradictions_found=[
            localize_contradiction_dict(case.id, c, resolved_lang) for c in (sol.contradictions or [])
        ],
        score_breakdown=score_breakdown,
        reasoning_feedback=localized_feedback,
        achievements_unlocked=ach_out,
    )


@router.get("/sessions/{session_id}/solution")
async def get_solution(
    session_id: str,
    lang: str | None = None,
    accept_language: str | None = Header(default=None, alias="Accept-Language"),
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    sess = await get_owned_session(db, session_id, user)
    resolved_lang = _resolve_session_lang(lang, accept_language, sess)
    if sess.status not in ("completed", "abandoned"):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Classified: Submit your final accusation or abandon the case to unlock the solution.",
        )
    sol = (await db.execute(select(CaseSolution).where(CaseSolution.case_id == sess.case_id))).scalar_one()
    culprit = (await db.execute(select(Suspect).where(Suspect.id == sol.culprit_id))).scalar_one()
    loc_sol = localize_solution_dict(
        sess.case_id,
        {
            "motive": sol.motive,
            "explanation": sol.explanation,
            "authoritative_timeline": sol.authoritative_timeline or [],
        },
        resolved_lang,
    )
    return {
        "culprit_id": sol.culprit_id,
        "culprit_name": culprit.name,
        "motive": loc_sol["motive"],
        "explanation": loc_sol["explanation"],
        "required_evidence_ids": sol.required_evidence_ids,
        "authoritative_timeline": loc_sol["authoritative_timeline"],
    }
