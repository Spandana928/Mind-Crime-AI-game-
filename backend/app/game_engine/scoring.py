"""Deterministic 100-point investigation scoring engine."""

import re

from app.game_engine.rules import compute_grade, get_difficulty_rules


def _tokenize(text: str) -> set[str]:
    return {w for w in re.findall(r"[a-z0-9]+", (text or "").lower()) if len(w) > 2}


def calculate_score(
    *,
    accused_suspect_id: str,
    culprit_id: str,
    player_motive: str,
    actual_motive: str,
    motive_keywords: list[str],
    submitted_evidence_ids: list[str],
    discovered_evidence_ids: set[str],
    required_evidence_ids: list[str],
    reasoning_text: str,
    reconstructed_summary: str,
    player_timeline_events: list[dict],
    authoritative_timeline: list[dict],
    hints_used: int,
    difficulty: str,
) -> dict:
    """Calculate the transparent 100-point score deterministically on the backend."""
    # 1. Culprit (40 pts)
    culprit_correct = accused_suspect_id == culprit_id
    culprit_score = 40 if culprit_correct else 0

    # 2. Motive (15 pts)
    motive_tokens = _tokenize(player_motive)
    keyword_set = {k.lower() for k in (motive_keywords or [])}
    actual_tokens = _tokenize(actual_motive)
    hits = len(motive_tokens & (keyword_set | actual_tokens))
    if hits >= 2 or (player_motive.strip().lower() in actual_motive.lower() and len(player_motive.strip()) >= 5):
        motive_score = 15
    elif hits == 1:
        motive_score = 9
    elif motive_tokens:
        motive_score = 3
    else:
        motive_score = 0

    # 3. Supporting Evidence (20 pts) — only count VALID, DISCOVERED, REQUIRED evidence
    valid_submitted = set(submitted_evidence_ids) & discovered_evidence_ids
    required_set = set(required_evidence_ids)
    if required_set:
        matched_required = valid_submitted & required_set
        irrelevant_extra = len(valid_submitted - required_set)
        ratio = len(matched_required) / len(required_set)
        raw_ev_score = round(ratio * 20)
        # Small penalty if player dumps too many unrelated items
        noise_penalty = max(0, irrelevant_extra - 2) * 2
        evidence_score = max(0, min(20, raw_ev_score - noise_penalty))
    else:
        evidence_score = 0

    # 4. Logical Explanation (15 pts) — deterministic rubric anchored in key facts
    combined_reasoning = f"{reasoning_text} {reconstructed_summary}"
    reasoning_tokens = _tokenize(combined_reasoning)
    concept_terms = {
        "alibi",
        "contradict",
        "contradicts",
        "security",
        "record",
        "timeline",
        "camera",
        "motive",
        "evidence",
        "log",
        "fingerprint",
        "poison",
        "message",
        "badge",
        "transfer",
        "letter",
        "witness",
        "entered",
        "lied",
        "return",
        "returned",
        "keycard",
    } | keyword_set
    concept_hits = len(reasoning_tokens & concept_terms)
    length_bonus = 4 if len(reasoning_text.strip()) >= 80 else (2 if len(reasoning_text.strip()) >= 35 else 0)
    reasoning_score = min(15, length_bonus + min(11, concept_hits * 2))

    # 5. Timeline Reconstruction (10 pts)
    if player_timeline_events and authoritative_timeline:
        auth_words = _tokenize(" ".join(str(e.get("event", "")) + " " + str(e.get("time", "")) for e in authoritative_timeline))
        player_words = _tokenize(
            " ".join(str(e.get("event_description", "")) + " " + str(e.get("event_time", "")) for e in player_timeline_events)
        )
        overlap = len(auth_words & player_words)
        timeline_score = min(10, round((min(len(player_timeline_events), 5) / 5) * 4) + min(6, overlap))
    elif player_timeline_events:
        timeline_score = min(5, len(player_timeline_events))
    else:
        timeline_score = 0

    # Hint penalty (bounded by difficulty)
    diff_rules = get_difficulty_rules(difficulty)
    per_hint = int(diff_rules["hint_penalty_per_hint"])
    hint_penalty = min(15, hints_used * per_hint)

    raw_total = culprit_score + motive_score + evidence_score + reasoning_score + timeline_score
    final_score = max(0, min(100, raw_total - hint_penalty))
    grade = compute_grade(final_score)
    multiplier = float(diff_rules["xp_multiplier"])
    base_xp = round(final_score * multiplier)

    return {
        "culprit_score": culprit_score,
        "culprit_max": 40,
        "motive_score": motive_score,
        "motive_max": 15,
        "evidence_score": evidence_score,
        "evidence_max": 20,
        "reasoning_score": reasoning_score,
        "reasoning_max": 15,
        "timeline_score": timeline_score,
        "timeline_max": 10,
        "hint_penalty": hint_penalty,
        "final_score": final_score,
        "detective_grade": grade,
        "difficulty_multiplier": multiplier,
        "base_xp": base_xp,
        "solved_correctly": culprit_correct,
    }
