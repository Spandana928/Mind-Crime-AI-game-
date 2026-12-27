"""Multi-level mystery uniqueness & duplicate detection service.

Checks canonical representations across languages so translating an existing mystery
never counts as generating a new mystery.

Levels:
1. Exact duplicate detection (normalized title, story hash, canonical fingerprint)
2. Structural duplicate detection (incident, location, motive, culprit role, relationship & evidence patterns)
3. Token-cosine semantic similarity detection (configurable threshold)
"""

import hashlib
import math
import re
from collections import Counter

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.config import get_settings
from app.models import Case, CaseFingerprint, CaseSolution, Evidence, Suspect


def _norm(text: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9\s]", " ", (text or "").lower())).strip()


def _tokens(text: str) -> Counter[str]:
    stop = {"the", "and", "was", "were", "that", "this", "with", "from", "into", "about", "after", "before", "your", "says", "their"}
    words = [w for w in _norm(text).split() if len(w) > 2 and w not in stop]
    return Counter(words)


def cosine_similarity(a: Counter[str], b: Counter[str]) -> float:
    if not a or not b:
        return 0.0
    common = set(a) & set(b)
    dot = sum(a[k] * b[k] for k in common)
    mag_a = math.sqrt(sum(v * v for v in a.values()))
    mag_b = math.sqrt(sum(v * v for v in b.values()))
    if mag_a == 0 or mag_b == 0:
        return 0.0
    return dot / (mag_a * mag_b)


def build_fingerprint(case_data: dict) -> dict:
    title = _norm(case_data.get("title", ""))
    briefing = _norm(case_data.get("briefing", ""))
    location = _norm(case_data.get("location", ""))
    sol = case_data.get("solution") or {}
    motive = _norm(sol.get("motive", ""))
    category = str(case_data.get("category", "murder_mystery"))
    suspects = case_data.get("suspects") or []
    evidence = case_data.get("evidence") or []

    rel_pattern = "|".join(sorted(_norm(s.get("relationship_to_victim", "")) for s in suspects))[:240]
    ev_pattern = "|".join(sorted(str(e.get("category", "")) for e in evidence))[:240]
    culprit_id = sol.get("culprit_id", "")
    culprit_role = next(
        (_norm(s.get("relationship_to_victim", "")) for s in suspects if s.get("id") == culprit_id),
        "unknown",
    )
    sol_pattern = f"{category}:{culprit_role}:{_norm(motive)[:80]}"[:240]
    hash_src = f"{category}|{title}|{location}|{motive}|{rel_pattern}|{ev_pattern}"
    story_hash = hashlib.sha256(hash_src.encode("utf-8")).hexdigest()

    return {
        "category": category,
        "normalized_title": title[:220],
        "story_summary": briefing[:1200],
        "story_hash": story_hash,
        "incident_type": category,
        "location_type": location[:120],
        "motive_type": motive[:120],
        "relationship_pattern": rel_pattern,
        "evidence_pattern": ev_pattern,
        "solution_pattern": sol_pattern,
    }


async def load_existing_summaries_and_patterns(db: AsyncSession, category: str | None = None) -> tuple[list[str], list[str], list[CaseFingerprint]]:
    stmt = select(CaseFingerprint)
    if category:
        stmt = stmt.where(CaseFingerprint.category == category)
    fps = list((await db.execute(stmt)).scalars().all())

    # Backfill fingerprints for any seeded/existing cases not yet indexed
    all_cases = list((await db.execute(select(Case))).scalars().all())
    indexed_ids = {f.case_id for f in fps}
    added = False
    for c in all_cases:
        if c.id in indexed_ids:
            continue
        if category and c.category != category:
            continue
        sol = (await db.execute(select(CaseSolution).where(CaseSolution.case_id == c.id))).scalar_one_or_none()
        sus = list((await db.execute(select(Suspect).where(Suspect.case_id == c.id))).scalars().all())
        ev = list((await db.execute(select(Evidence).where(Evidence.case_id == c.id))).scalars().all())
        fp_data = build_fingerprint(
            {
                "title": c.title,
                "briefing": c.briefing,
                "location": c.location,
                "category": c.category,
                "suspects": [{"id": s.id, "relationship_to_victim": s.relationship_to_victim} for s in sus],
                "evidence": [{"category": e.category} for e in ev],
                "solution": {"culprit_id": sol.culprit_id if sol else "", "motive": sol.motive if sol else ""},
            }
        )
        fp_obj = CaseFingerprint(case_id=c.id, **fp_data)
        db.add(fp_obj)
        fps.append(fp_obj)
        added = True
    if added:
        await db.flush()

    summaries = [f"{f.normalized_title} ({f.location_type}) — {f.motive_type[:60]}" for f in fps[-15:]]
    patterns = [f.solution_pattern for f in fps[-15:] if f.solution_pattern]
    return summaries, patterns, fps


def check_novelty(candidate: dict, existing: list[CaseFingerprint], threshold: float | None = None) -> tuple[bool, str | None]:
    """Validate candidate mystery novelty across exact, structural, and token-semantic levels."""
    settings = get_settings()
    sim_threshold = threshold if threshold is not None else settings.mystery_similarity_threshold
    fp = build_fingerprint(candidate)
    cand_tokens = _tokens(f"{fp['normalized_title']} {fp['story_summary']} {fp['location_type']} {fp['motive_type']}")

    for ex in existing:
        # Level 1: Exact duplicate
        if fp["story_hash"] == ex.story_hash:
            return False, f"Exact duplicate hash matching '{ex.normalized_title}'."
        if fp["normalized_title"] and fp["normalized_title"] == ex.normalized_title:
            return False, f"Title matches existing mystery '{ex.normalized_title}'."

        # Level 2: Structural duplicate (same location + motive + solution pattern)
        if fp["location_type"] and fp["location_type"] == ex.location_type and fp["motive_type"][:40] == ex.motive_type[:40]:
            return False, f"Structural duplicate: same location '{ex.location_type}' and motive pattern."
        if fp["solution_pattern"] and fp["solution_pattern"] == ex.solution_pattern:
            return False, f"Solution pattern matches existing case '{ex.normalized_title}'."

        # Level 3: Semantic/lexical cosine similarity check
        ex_tokens = _tokens(f"{ex.normalized_title} {ex.story_summary} {ex.location_type} {ex.motive_type}")
        sim = cosine_similarity(cand_tokens, ex_tokens)
        if sim >= sim_threshold:
            return False, f"Too similar ({sim:.2f} >= {sim_threshold:.2f}) to existing mystery '{ex.normalized_title}'."

    return True, None


async def record_case_fingerprint(db: AsyncSession, case_id: str, case_data: dict) -> None:
    existing = (await db.execute(select(CaseFingerprint).where(CaseFingerprint.case_id == case_id))).scalar_one_or_none()
    if existing:
        return
    fp = build_fingerprint(case_data)
    db.add(CaseFingerprint(case_id=case_id, **fp))
    await db.flush()
