"""Database seeder for achievements, curated cases, and daily challenge."""

from datetime import date

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.game_engine.curated_cases import CURATED_CASES
from app.game_engine.rules import ACHIEVEMENT_DEFINITIONS
from app.models import (
    Achievement,
    Case,
    CaseRelationship,
    CaseSolution,
    CrimeScene,
    DailyChallenge,
    Evidence,
    Suspect,
)


async def persist_case_definition(db: AsyncSession, case_data: dict, *, created_by: str | None = None, is_daily: bool = False) -> Case:
    """Persist a full case definition atomically with separated private solution."""
    existing = await db.execute(select(Case).where(Case.id == case_data["id"]))
    found = existing.scalar_one_or_none()
    if found:
        return found

    case_obj = Case(
        id=case_data["id"],
        case_number=case_data.get("case_number", "MC-2026-GEN"),
        title=case_data["title"],
        category=case_data["category"],
        difficulty=case_data["difficulty"],
        briefing=case_data["briefing"],
        incident_summary=case_data.get("incident_summary", ""),
        victim_profile=case_data.get("victim_profile", {}),
        location=case_data["location"],
        time_period=case_data.get("time_period", "Present Day"),
        objectives=case_data.get("objectives", []),
        is_curated=case_data.get("is_curated", False),
        is_daily=is_daily or case_data.get("is_daily", False),
        is_mock_generated=case_data.get("is_mock_generated", True),
        created_by_user_id=created_by,
        generation_status="ready",
    )
    db.add(case_obj)

    for s in case_data.get("suspects", []):
        db.add(
            Suspect(
                id=s["id"],
                case_id=case_obj.id,
                name=s["name"],
                age=s.get("age", 35),
                occupation=s.get("occupation", "Associate"),
                role_type=s.get("role_type", "suspect"),
                relationship_to_victim=s.get("relationship_to_victim", "Associate"),
                personality=s.get("personality", ""),
                speaking_style=s.get("speaking_style", ""),
                background=s.get("background", ""),
                avatar_url=s.get("avatar_url", "michael-carter"),
                public_profile=s.get("public_profile", {}),
                private_character_data=s.get("private_character_data", {}),
            )
        )

    for e in case_data.get("evidence", []):
        db.add(
            Evidence(
                id=e["id"],
                case_id=case_obj.id,
                title=e["title"],
                category=e["category"],
                description=e["description"],
                document_text=e.get("document_text", ""),
                location_label=e.get("location_label", "Crime Scene"),
                discovery_time_label=e.get("discovery_time_label", ""),
                asset_url=e.get("asset_url", ""),
                is_initial=e.get("is_initial", False),
                is_red_herring=e.get("is_red_herring", False),
                related_suspect_ids=e.get("related_suspect_ids", []),
                discovery_conditions=e.get("discovery_conditions", {}),
                private_metadata=e.get("private_metadata", {}),
            )
        )

    for sc in case_data.get("scenes", []):
        db.add(
            CrimeScene(
                id=sc["id"],
                case_id=case_obj.id,
                title=sc["title"],
                description=sc.get("description", ""),
                theme=sc.get("theme", "mansion_study"),
                background_asset=sc.get("background_asset", "mansion-study"),
                scene_configuration=sc.get("scene_configuration", {}),
            )
        )

    for rel in case_data.get("relationships", []):
        db.add(
            CaseRelationship(
                case_id=case_obj.id,
                source_entity_id=rel["source"],
                target_entity_id=rel["target"],
                relationship_type=rel["type"],
                label=rel.get("label", ""),
            )
        )

    sol = case_data["solution"]
    db.add(
        CaseSolution(
            case_id=case_obj.id,
            culprit_id=sol["culprit_id"],
            motive=sol["motive"],
            motive_keywords=sol.get("motive_keywords", []),
            explanation=sol["explanation"],
            required_evidence_ids=sol.get("required_evidence_ids", []),
            authoritative_timeline=sol.get("authoritative_timeline", []),
            hint_ladder=sol.get("hint_ladder", []),
            contradictions=sol.get("contradictions", []),
            scoring_rubric=sol.get("scoring_rubric", {}),
        )
    )

    await db.flush()
    return case_obj


async def seed_initial_data(db: AsyncSession) -> None:
    """Idempotently seed achievements, curated cases, and today's daily challenge."""
    for ach in ACHIEVEMENT_DEFINITIONS:
        res = await db.execute(select(Achievement).where(Achievement.id == ach["id"]))
        if not res.scalar_one_or_none():
            db.add(Achievement(**ach))

    for case_data in CURATED_CASES:
        await persist_case_definition(db, case_data)

    today = date.today()
    dc_res = await db.execute(select(DailyChallenge).where(DailyChallenge.challenge_date == today))
    if not dc_res.scalar_one_or_none():
        # Rotate deterministically across curated cases by ordinal day
        daily_case_data = CURATED_CASES[today.toordinal() % len(CURATED_CASES)]
        db.add(DailyChallenge(case_id=daily_case_data["id"], challenge_date=today, status="active"))

    await db.commit()
