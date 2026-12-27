"""Deterministic game engine rules: difficulties, ranks, XP multipliers, and achievements."""

DIFFICULTY_RULES: dict[str, dict] = {
    "rookie": {
        "label": "Rookie",
        "suspects_range": "3",
        "evidence_range": "5–6",
        "max_hints": -1,  # -1 means unlimited
        "hint_penalty_per_hint": 0,
        "false_clues": "None",
        "behavior": "Simple",
        "time_limit_minutes": None,
        "xp_multiplier": 1.0,
    },
    "detective": {
        "label": "Detective",
        "suspects_range": "4–5",
        "evidence_range": "8–10",
        "max_hints": 3,
        "hint_penalty_per_hint": 4,
        "false_clues": "Few",
        "behavior": "Defensive",
        "time_limit_minutes": 45,
        "xp_multiplier": 1.5,
    },
    "expert": {
        "label": "Expert",
        "suspects_range": "6–8",
        "evidence_range": "12–15",
        "max_hints": 1,
        "hint_penalty_per_hint": 6,
        "false_clues": "Several",
        "behavior": "Adaptive",
        "time_limit_minutes": 30,
        "xp_multiplier": 2.0,
    },
    "legendary": {
        "label": "Legendary",
        "suspects_range": "8–10",
        "evidence_range": "15–20",
        "max_hints": 0,
        "hint_penalty_per_hint": 0,
        "false_clues": "Complex",
        "behavior": "Highly complex",
        "time_limit_minutes": 15,
        "xp_multiplier": 3.0,
    },
}

RANK_LADDER: list[tuple[int, str]] = [
    (0, "Rookie"),
    (150, "Junior Investigator"),
    (400, "Detective"),
    (800, "Senior Detective"),
    (1350, "Inspector"),
    (2100, "Chief Inspector"),
    (3100, "Elite Investigator"),
    (4500, "Master Detective"),
    (6500, "Legendary Detective"),
]

ACHIEVEMENT_DEFINITIONS: list[dict] = [
    {
        "id": "first_investigation",
        "title": "First Investigation",
        "description": "Open your very first confidential case file.",
        "icon": "folder-open",
        "xp_reward": 25,
        "unlock_condition": {"type": "sessions_started", "min": 1},
    },
    {
        "id": "first_case_solved",
        "title": "First Case Solved",
        "description": "Successfully identify the true culprit and close a case.",
        "icon": "check-circle",
        "xp_reward": 75,
        "unlock_condition": {"type": "cases_solved", "min": 1},
    },
    {
        "id": "perfect_investigation",
        "title": "Perfect Investigation",
        "description": "Achieve a score of 95 or higher on any case.",
        "icon": "crown",
        "xp_reward": 150,
        "unlock_condition": {"type": "score_min", "min": 95},
    },
    {
        "id": "no_hints_used",
        "title": "No Hints Used",
        "description": "Solve a case cleanly without requesting a single hint.",
        "icon": "brain",
        "xp_reward": 100,
        "unlock_condition": {"type": "solved_no_hints", "min": 1},
    },
    {
        "id": "evidence_master",
        "title": "Evidence Master",
        "description": "Discover every single piece of evidence in a case.",
        "icon": "search",
        "xp_reward": 80,
        "unlock_condition": {"type": "all_evidence_found", "min": 1},
    },
    {
        "id": "contradiction_hunter",
        "title": "Contradiction Hunter",
        "description": "Catch a suspect in a proven contradiction by presenting evidence.",
        "icon": "zap",
        "xp_reward": 90,
        "unlock_condition": {"type": "contradiction_found", "min": 1},
    },
    {
        "id": "master_interrogator",
        "title": "Master Interrogator",
        "description": "Question suspects at least 10 times across your investigations.",
        "icon": "message-square",
        "xp_reward": 75,
        "unlock_condition": {"type": "interrogations", "min": 10},
    },
    {
        "id": "cold_case_specialist",
        "title": "Cold Case Specialist",
        "description": "Close an archived Cold Case mystery.",
        "icon": "archive",
        "xp_reward": 120,
        "unlock_condition": {"type": "category_solved", "category": "cold_case"},
    },
    {
        "id": "cyber_detective",
        "title": "Cyber Detective",
        "description": "Solve a Cybercrime Investigation inside the forensic sandbox.",
        "icon": "shield-alert",
        "xp_reward": 120,
        "unlock_condition": {"type": "category_solved", "category": "cybercrime"},
    },
    {
        "id": "mystery_marathon",
        "title": "Mystery Marathon",
        "description": "Solve 5 distinct investigations.",
        "icon": "flame",
        "xp_reward": 200,
        "unlock_condition": {"type": "cases_solved", "min": 5},
    },
    {
        "id": "legendary_investigator",
        "title": "Legendary Investigator",
        "description": "Solve a case on Legendary difficulty.",
        "icon": "trophy",
        "xp_reward": 300,
        "unlock_condition": {"type": "difficulty_solved", "difficulty": "legendary"},
    },
    {
        "id": "daily_challenge_champion",
        "title": "Daily Challenge Champion",
        "description": "Successfully complete a Daily Detective Challenge.",
        "icon": "calendar-check",
        "xp_reward": 150,
        "unlock_condition": {"type": "daily_solved", "min": 1},
    },
]


def get_difficulty_rules(difficulty: str) -> dict:
    return DIFFICULTY_RULES.get(difficulty.lower(), DIFFICULTY_RULES["detective"])


def compute_rank(total_xp: int) -> tuple[str, str, int, float]:
    current_rank = RANK_LADDER[0][1]
    current_floor = 0
    next_rank = RANK_LADDER[-1][1]
    next_xp = RANK_LADDER[-1][0]

    for idx, (threshold, rank_name) in enumerate(RANK_LADDER):
        if total_xp >= threshold:
            current_rank = rank_name
            current_floor = threshold
            if idx + 1 < len(RANK_LADDER):
                next_xp, next_rank = RANK_LADDER[idx + 1]
            else:
                next_xp, next_rank = threshold, rank_name

    if next_xp <= current_floor:
        pct = 100.0
    else:
        pct = round(min(100.0, max(0.0, (total_xp - current_floor) / (next_xp - current_floor) * 100)), 1)
    return current_rank, next_rank, next_xp, pct


def compute_grade(score: int) -> str:
    if score >= 95:
        return "Master Detective"
    if score >= 85:
        return "Elite Investigator"
    if score >= 70:
        return "Senior Detective"
    if score >= 55:
        return "Detective"
    if score >= 40:
        return "Junior Investigator"
    return "Rookie"
