"""Shared serializers ensuring private case/solution data never leaks to public APIs."""

from app.game_engine.rules import get_difficulty_rules
from app.models import (
    Case,
    CharacterState,
    CrimeScene,
    DiscoveredEvidence,
    Evidence,
    GameSession,
    Suspect,
)
from app.services.image_service import resolve_character_avatar_url, resolve_scene_asset_url


def serialize_suspect_public(suspect: Suspect, state: CharacterState | None = None, revealed: list[str] | None = None) -> dict:
    return {
        "id": suspect.id,
        "name": suspect.name,
        "age": suspect.age,
        "occupation": suspect.occupation,
        "role_type": suspect.role_type,
        "relationship_to_victim": suspect.relationship_to_victim,
        "personality": suspect.personality,
        "background": suspect.background,
        "avatar_url": resolve_character_avatar_url(suspect.avatar_url, suspect.id),
        "alibi_public": (suspect.public_profile or {}).get("alibi_public", ""),
        "trust_level": state.trust_level if state else 50,
        "stress_level": state.stress_level if state else 20,
        "emotion": state.emotion if state else "guarded",
        "expression": state.expression if state else "neutral",
        "interrogation_count": state.interrogation_count if state else 0,
        "revealed_statements": revealed or [],
    }


def serialize_evidence_public(ev: Evidence, disc: DiscoveredEvidence | None = None) -> dict:
    is_discovered = disc is not None or ev.is_initial
    return {
        "id": ev.id,
        "title": ev.title,
        "category": ev.category,
        "description": ev.description,
        "document_text": ev.document_text if is_discovered else "",
        "location_label": ev.location_label,
        "discovery_time_label": ev.discovery_time_label,
        "asset_url": ev.asset_url,
        "is_initial": ev.is_initial,
        "related_suspect_ids": ev.related_suspect_ids or [],
        "discovered": is_discovered,
        "examined": disc.examined if disc else ev.is_initial,
        "player_note": disc.player_note if disc else "",
        "discovered_at": disc.discovered_at if disc else None,
    }


def serialize_scene_public(scene: CrimeScene, discovered_ids: set[str]) -> dict:
    raw_hotspots = (scene.scene_configuration or {}).get("hotspots", [])
    hotspots = []
    for hs in raw_hotspots:
        eid = hs.get("evidence_id")
        hotspots.append(
            {
                "id": hs["id"],
                "x": float(hs["x"]),
                "y": float(hs["y"]),
                "width": float(hs.get("width", 0.12)),
                "height": float(hs.get("height", 0.12)),
                "label": hs["label"],
                "description": hs.get("description", ""),
                "evidence_id": eid,
                "discovered": bool(eid and eid in discovered_ids),
            }
        )
    return {
        "id": scene.id,
        "title": scene.title,
        "description": scene.description,
        "theme": scene.theme,
        "background_asset": resolve_scene_asset_url(scene.theme, scene.background_asset),
        "hotspots": hotspots,
    }


def serialize_briefing(
    case: Case,
    suspects: list[Suspect],
    evidence_items: list[Evidence],
    scenes: list[CrimeScene],
) -> dict:
    initial_ev = [serialize_evidence_public(e) for e in evidence_items if e.is_initial]
    return {
        "id": case.id,
        "case_number": case.case_number,
        "title": case.title,
        "category": case.category,
        "difficulty": case.difficulty,
        "location": case.location,
        "time_period": case.time_period,
        "briefing": case.briefing,
        "incident_summary": case.incident_summary,
        "victim_profile": case.victim_profile or {},
        "objectives": case.objectives or [],
        "is_curated": case.is_curated,
        "is_mock_generated": case.is_mock_generated,
        "suspects": [serialize_suspect_public(s) for s in suspects],
        "initial_evidence": initial_ev,
        "total_evidence_count": len(evidence_items),
        "scenes_summary": [
            {"id": sc.id, "title": sc.title, "theme": sc.theme} for sc in scenes
        ],
        "difficulty_rules": get_difficulty_rules(case.difficulty),
    }


def serialize_session(
    sess: GameSession,
    case: Case,
    *,
    discovered_count: int,
    total_evidence_count: int,
    interrogated_count: int,
    total_suspects_count: int,
) -> dict:
    from app.config import get_settings

    settings = get_settings()
    return {
        "id": sess.id,
        "case_id": sess.case_id,
        "case_title": case.title,
        "case_number": case.case_number,
        "category": case.category,
        "difficulty": sess.difficulty,
        "status": sess.status,
        "language": sess.language,
        "hints_used": sess.hints_used,
        "max_hints": sess.max_hints,
        "elapsed_time_seconds": sess.elapsed_time_seconds,
        "discovered_evidence_count": discovered_count,
        "total_evidence_count": total_evidence_count,
        "interrogated_suspects_count": interrogated_count,
        "total_suspects_count": total_suspects_count,
        "final_score": sess.final_score,
        "detective_grade": sess.detective_grade,
        "xp_earned": sess.xp_earned,
        "solved_correctly": sess.solved_correctly,
        "is_mock_mode": settings.ai_provider == "mock" or case.is_mock_generated,
        "difficulty_rules": get_difficulty_rules(sess.difficulty),
        "started_at": sess.started_at,
        "completed_at": sess.completed_at,
        "updated_at": sess.updated_at,
    }
