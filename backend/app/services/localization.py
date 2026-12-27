"""Centralized backend localization & translation cache service.

Separates immutable canonical case data from player-visible localized representations.
Supports:
- Instant zero-latency catalog translations for curated cases (simplified EN, HI, KN)
- Database caching (`localized_contents`) for dynamic AI cases and conversation messages
- Live AI structured translation when a non-mock provider is configured
- Strict preservation of IDs, culprits, motives, timelines, dates, numbers, and negations
"""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import LocalizedContent
from app.prompts.templates import LANGUAGE_NAMES, TRANSLATION_PROMPT
from app.providers import BaseAIProvider, get_ai_provider
from app.services.localized_catalog import (
    ACHIEVEMENT_TRANSLATIONS,
    CASE_TRANSLATIONS,
    RANK_TRANSLATIONS,
    SUPPORTED_LANGUAGES,
)


def normalize_language(raw: str | None, fallback: str = "en") -> str:
    """Validate and normalize a language code or Accept-Language header."""
    if not raw:
        return fallback if fallback in SUPPORTED_LANGUAGES else "en"
    primary = raw.split(",")[0].strip().split(";")[0].strip().lower()
    code = primary.split("-")[0]
    if code in SUPPORTED_LANGUAGES:
        return code
    return fallback if fallback in SUPPORTED_LANGUAGES else "en"


def localize_rank(rank: str, language: str) -> str:
    lang = normalize_language(language)
    return RANK_TRANSLATIONS.get(rank, {}).get(lang, rank)


def localize_achievement(ach_id: str, title: str, description: str, language: str) -> tuple[str, str]:
    lang = normalize_language(language)
    entry = ACHIEVEMENT_TRANSLATIONS.get(ach_id, {}).get(lang)
    if entry:
        return entry["title"], entry["description"]
    return title, description


def get_case_translation(case_id: str, language: str) -> dict | None:
    lang = normalize_language(language)
    return CASE_TRANSLATIONS.get(case_id, {}).get(lang)


def localize_case_summary_fields(case_id: str, title: str, location: str, time_period: str, language: str) -> dict:
    tr = get_case_translation(case_id, language)
    if not tr:
        return {"title": title, "location": location, "time_period": time_period}
    return {
        "title": tr.get("title", title),
        "location": tr.get("location", location),
        "time_period": tr.get("time_period", time_period),
    }


def localize_briefing_dict(briefing: dict, language: str) -> dict:
    lang = normalize_language(language)
    tr = get_case_translation(briefing["id"], lang)
    if not tr:
        return briefing
    out = dict(briefing)
    out["title"] = tr.get("title", briefing["title"])
    out["location"] = tr.get("location", briefing["location"])
    out["time_period"] = tr.get("time_period", briefing["time_period"])
    out["briefing"] = tr.get("briefing", briefing["briefing"])
    out["incident_summary"] = tr.get("incident_summary", briefing["incident_summary"])
    if tr.get("victim_profile"):
        out["victim_profile"] = {**(briefing.get("victim_profile") or {}), **tr["victim_profile"]}
    if tr.get("objectives"):
        out["objectives"] = tr["objectives"]
    sus_tr = tr.get("suspects", {})
    out["suspects"] = [
        {**s, **sus_tr.get(s["id"], {})} for s in briefing.get("suspects", [])
    ]
    ev_tr = tr.get("evidence", {})
    out["initial_evidence"] = [
        {**e, **ev_tr.get(e["id"], {})} for e in briefing.get("initial_evidence", [])
    ]
    sc_tr = tr.get("scenes", {})
    out["scenes_summary"] = [
        {**sc, "title": sc_tr.get(sc["id"], {}).get("title", sc["title"])}
        for sc in briefing.get("scenes_summary", [])
    ]
    return out


def localize_suspect_dict(case_id: str, suspect_dict: dict, language: str) -> dict:
    tr = get_case_translation(case_id, language)
    if not tr:
        return suspect_dict
    patch = tr.get("suspects", {}).get(suspect_dict["id"])
    return {**suspect_dict, **patch} if patch else suspect_dict


def localize_evidence_dict(case_id: str, evidence_dict: dict, language: str) -> dict:
    tr = get_case_translation(case_id, language)
    if not tr:
        return evidence_dict
    patch = tr.get("evidence", {}).get(evidence_dict["id"])
    return {**evidence_dict, **patch} if patch else evidence_dict


def localize_scene_dict(case_id: str, scene_dict: dict, language: str) -> dict:
    tr = get_case_translation(case_id, language)
    if not tr:
        return scene_dict
    sc_patch = tr.get("scenes", {}).get(scene_dict["id"])
    if not sc_patch:
        return scene_dict
    out = dict(scene_dict)
    out["title"] = sc_patch.get("title", out["title"])
    out["description"] = sc_patch.get("description", out["description"])
    hs_tr = sc_patch.get("hotspots", {})
    out["hotspots"] = [
        {**hs, **hs_tr.get(hs["id"], {})} for hs in out.get("hotspots", [])
    ]
    return out


def localize_hint_text(case_id: str, level: int, fallback_text: str, language: str) -> str:
    tr = get_case_translation(case_id, language)
    if not tr:
        return fallback_text
    return tr.get("hints", {}).get(level, fallback_text)


def localize_contradiction_dict(case_id: str, item: dict, language: str) -> dict:
    tr = get_case_translation(case_id, language)
    if not tr:
        return item
    patch = tr.get("contradictions", {}).get(item.get("id", ""))
    return {**item, **patch} if patch else item


def localize_solution_dict(case_id: str, sol_dict: dict, language: str) -> dict:
    tr = get_case_translation(case_id, language)
    if not tr or not tr.get("solution"):
        return sol_dict
    return {**sol_dict, **tr["solution"]}


def localize_evaluation_feedback(
    *,
    solved_correctly: bool,
    culprit_name: str,
    evidence_matched: int,
    evidence_required: int,
    language: str,
) -> str:
    lang = normalize_language(language)
    if lang == "hi":
        if solved_correctly:
            return (
                f"अच्छा काम, डिटेक्टिव! आपने सही दोषी ({culprit_name}) को पहचाना और "
                f"{evidence_matched}/{evidence_required} मुख्य सबूत जोड़े।"
            )
        return (
            f"असली दोषी {culprit_name} था। आपने {evidence_matched}/{evidence_required} मुख्य सबूत जोड़े। "
            "सच्ची समयरेखा और बयानों को फिर से देखें।"
        )
    if lang == "kn":
        if solved_correctly:
            return (
                f"ಚೆನ್ನಾಗಿದೆ, ಡಿಟೆಕ್ಟಿವ್! ನೀವು ನಿಜವಾದ ಅಪರಾಧಿ ({culprit_name}) ಅವರನ್ನು ಪತ್ತೆಹಚ್ಚಿ "
                f"{evidence_matched}/{evidence_required} ಮುಖ್ಯ ಸಾಕ್ಷ್ಯಗಳನ್ನು ಜೋಡಿಸಿದ್ದೀರಿ."
            )
        return (
            f"ನಿಜವಾದ ಅಪರಾಧಿ {culprit_name}. ನೀವು {evidence_matched}/{evidence_required} ಮುಖ್ಯ ಸಾಕ್ಷ್ಯಗಳನ್ನು ಜೋಡಿಸಿದ್ದೀರಿ. "
            "ನಿಜವಾದ ಕಾಲಾನುಕ್ರಮವನ್ನು ಮತ್ತೆ ಪರಿಶೀಲಿಸಿ."
        )
    if solved_correctly:
        return (
            f"Good work, Detective! You found the right culprit ({culprit_name}) and matched "
            f"{evidence_matched}/{evidence_required} key clues."
        )
    return (
        f"The real culprit was {culprit_name}. You matched {evidence_matched}/{evidence_required} key clues. "
        "Review the real timeline and see which statement did not match the evidence."
    )


async def get_cached_translation(db: AsyncSession, cache_key: str) -> dict | None:
    res = await db.execute(select(LocalizedContent).where(LocalizedContent.cache_key == cache_key))
    row = res.scalar_one_or_none()
    return row.payload if row else None


async def set_cached_translation(
    db: AsyncSession,
    *,
    cache_key: str,
    entity_type: str,
    entity_id: str,
    language: str,
    payload: dict,
    content_version: int = 1,
) -> None:
    existing = await db.execute(select(LocalizedContent).where(LocalizedContent.cache_key == cache_key))
    row = existing.scalar_one_or_none()
    if row:
        row.payload = payload
    else:
        db.add(
            LocalizedContent(
                cache_key=cache_key,
                entity_type=entity_type,
                entity_id=entity_id,
                language=language,
                content_version=content_version,
                payload=payload,
            )
        )
    await db.flush()


async def translate_text_cached(
    db: AsyncSession,
    *,
    cache_key: str,
    entity_type: str,
    entity_id: str,
    text: str,
    target_language: str,
    provider: BaseAIProvider | None = None,
) -> str:
    """Translate a dynamic text string with DB caching. Uses live AI when configured."""
    lang = normalize_language(target_language)
    if lang == "en" or not text:
        return text

    cached = await get_cached_translation(db, cache_key)
    if cached and cached.get("text"):
        return str(cached["text"])

    ai = provider or get_ai_provider()
    if ai.name != "mock":
        try:
            prompt = TRANSLATION_PROMPT.format(selected_language=LANGUAGE_NAMES.get(lang, lang))
            translated = await ai.generate_json(
                system_prompt=prompt,
                user_prompt=f'{{"text": {text!r}}}',
                task="translation",
            )
            out_text = str(translated.get("text") or text)
            await set_cached_translation(
                db,
                cache_key=cache_key,
                entity_type=entity_type,
                entity_id=entity_id,
                language=lang,
                payload={"text": out_text},
            )
            return out_text
        except Exception:
            return text

    return text


async def translate_conversation_history(
    db: AsyncSession,
    *,
    session_id: str,
    messages: list,
    suspect: dict,
    evidence_map: dict[str, dict],
    target_language: str,
) -> list[dict]:
    """Translate existing suspect conversation messages into the selected language WITHOUT restarting the case.

    Original player-written messages are always preserved.
    """
    from app.providers.mock_provider import MockAIProvider

    lang = normalize_language(target_language)
    mock = MockAIProvider()
    provider = get_ai_provider()
    out: list[dict] = []
    history_so_far = 0

    for msg in messages:
        base = {
            "id": msg.id,
            "suspect_id": msg.suspect_id,
            "sender": msg.sender,
            "message": msg.message,
            "original_message": msg.message,
            "emotion": msg.emotion,
            "expression": msg.expression,
            "presented_evidence_id": msg.presented_evidence_id,
            "referenced_fact_ids": msg.referenced_fact_ids or [],
            "is_pinned": msg.is_pinned,
            "created_at": msg.created_at,
        }
        if msg.sender == "player":
            # Preserve user-written question as requested
            out.append(base)
            continue

        # Check cached translation first
        cache_key = f"msg:{session_id}:{msg.id}:{lang}"
        cached = await get_cached_translation(db, cache_key)
        if cached and cached.get("text"):
            base["message"] = str(cached["text"])
            out.append(base)
            history_so_far += 1
            continue

        if provider.name != "mock":
            tr = await translate_text_cached(
                db,
                cache_key=cache_key,
                entity_type="message",
                entity_id=msg.id,
                text=msg.message,
                target_language=lang,
                provider=provider,
            )
            base["message"] = tr
        else:
            # Regenerate natural everyday phrasing in target language using the SAME turn context & evidence
            prev_player_q = ""
            for prev in reversed(out):
                if prev["sender"] == "player":
                    prev_player_q = prev["message"]
                    break
            ev_item = evidence_map.get(msg.presented_evidence_id) if msg.presented_evidence_id else None
            rendered = mock.generate_suspect_turn(
                suspect=suspect,
                question=prev_player_q,
                evidence_item=ev_item,
                history_count=history_so_far,
                language=lang,
            )
            base["message"] = rendered["dialogue"]
            await set_cached_translation(
                db,
                cache_key=cache_key,
                entity_type="message",
                entity_id=msg.id,
                language=lang,
                payload={"text": rendered["dialogue"]},
            )
        history_so_far += 1
        out.append(base)

    await db.commit()
    return out
