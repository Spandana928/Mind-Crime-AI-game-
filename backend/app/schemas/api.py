from datetime import date, datetime
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field

# --- Auth & User ---


class GuestAuthRequest(BaseModel):
    username: str = Field(default="Detective Guest", min_length=2, max_length=60)
    preferred_language: str = Field(default="en", pattern="^(en|hi|kn)$")


class RegisterRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)
    username: str = Field(min_length=2, max_length=60)
    preferred_language: str = Field(default="en", pattern="^(en|hi|kn)$")


class LoginRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=1, max_length=128)


class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    email: str | None = None
    username: str
    avatar_url: str
    role: str
    is_guest: bool
    email_verified: bool
    detective_rank: str
    total_xp: int
    preferred_language: str
    preferred_mode: str
    experience_level: str
    onboarding_completed: bool
    created_at: datetime


class UserUpdate(BaseModel):
    username: str | None = Field(default=None, min_length=2, max_length=60)
    avatar_url: str | None = Field(default=None, max_length=300)
    preferred_language: str | None = Field(default=None, pattern="^(en|hi|kn)$")
    preferred_mode: str | None = Field(default=None, max_length=40)
    experience_level: str | None = Field(default=None, max_length=32)
    onboarding_completed: bool | None = None


class AuthResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserOut


class UserStatisticsOut(BaseModel):
    cases_played: int
    cases_solved: int
    cases_failed: int
    active_cases: int
    accuracy_percentage: float
    average_score: float
    total_evidence_found: int
    total_interrogations: int
    total_xp: int
    detective_rank: str
    next_rank: str
    next_rank_xp: int
    rank_progress_pct: float
    recent_scores: list[dict[str, Any]]
    category_breakdown: list[dict[str, Any]]


class AchievementOut(BaseModel):
    id: str
    title: str
    description: str
    icon: str
    xp_reward: int
    unlocked: bool = False
    unlocked_at: datetime | None = None


# --- Cases (Strictly Public Representations!) ---


GameCategory = Literal[
    "murder_mystery",
    "grand_theft",
    "missing_person",
    "cybercrime",
    "corporate_conspiracy",
    "supernatural",
    "custom",
    "cold_case",
    "daily_challenge",
]

DifficultyLevel = Literal["rookie", "detective", "expert", "legendary"]


class CaseGenerateRequest(BaseModel):
    title: str | None = Field(default=None, max_length=160)
    category: GameCategory = "murder_mystery"
    difficulty: DifficultyLevel = "detective"
    language: str = Field(default="en", pattern="^(en|hi|kn)$")
    location: str | None = Field(default=None, max_length=160)
    theme: str | None = Field(default=None, max_length=160)
    time_period: str = Field(default="Present Day", max_length=80)
    suspect_count: int | None = Field(default=None, ge=3, le=10)
    story_preferences: str | None = Field(default=None, max_length=500)


class SessionLanguageUpdate(BaseModel):
    language: str = Field(pattern="^(en|hi|kn)$")


class SuspectPublicOut(BaseModel):
    id: str
    name: str
    age: int
    occupation: str
    role_type: str
    relationship_to_victim: str
    personality: str
    background: str
    avatar_url: str
    alibi_public: str = ""
    trust_level: int = 50
    stress_level: int = 20
    emotion: str = "guarded"
    expression: str = "neutral"
    interrogation_count: int = 0
    revealed_statements: list[str] = Field(default_factory=list)


class EvidencePublicOut(BaseModel):
    id: str
    title: str
    category: str
    description: str
    document_text: str = ""
    location_label: str
    discovery_time_label: str = ""
    asset_url: str = ""
    is_initial: bool = False
    related_suspect_ids: list[str] = Field(default_factory=list)
    discovered: bool = False
    examined: bool = False
    player_note: str = ""
    discovered_at: datetime | None = None


class CrimeSceneHotspotOut(BaseModel):
    id: str
    x: float
    y: float
    width: float = 0.1
    height: float = 0.1
    label: str
    description: str = ""
    evidence_id: str | None = None
    discovered: bool = False


class CrimeSceneOut(BaseModel):
    id: str
    title: str
    description: str
    theme: str
    background_asset: str
    hotspots: list[CrimeSceneHotspotOut] = Field(default_factory=list)


class CaseSummaryOut(BaseModel):
    id: str
    case_number: str
    title: str
    category: str
    difficulty: str
    location: str
    time_period: str
    is_curated: bool
    is_daily: bool
    is_mock_generated: bool
    suspect_count: int
    evidence_count: int
    scene_count: int
    created_at: datetime


class CaseBriefingOut(BaseModel):
    id: str
    case_number: str
    title: str
    category: str
    difficulty: str
    location: str
    time_period: str
    briefing: str
    incident_summary: str
    victim_profile: dict[str, Any]
    objectives: list[str]
    is_curated: bool
    is_mock_generated: bool
    suspects: list[SuspectPublicOut]
    initial_evidence: list[EvidencePublicOut]
    total_evidence_count: int
    scenes_summary: list[dict[str, Any]]
    difficulty_rules: dict[str, Any]


class DailyChallengeOut(BaseModel):
    challenge_date: date
    case: CaseBriefingOut
    completed_by_user: bool = False


# --- Game Sessions ---


class SessionCreateRequest(BaseModel):
    case_id: str
    difficulty: DifficultyLevel | None = None
    language: str = Field(default="en", pattern="^(en|hi|kn)$")


class SessionOut(BaseModel):
    id: str
    case_id: str
    case_title: str
    case_number: str
    category: str
    difficulty: str
    status: str
    language: str
    hints_used: int
    max_hints: int
    elapsed_time_seconds: int
    discovered_evidence_count: int
    total_evidence_count: int
    interrogated_suspects_count: int
    total_suspects_count: int
    final_score: int | None = None
    detective_grade: str | None = None
    xp_earned: int = 0
    solved_correctly: bool | None = None
    is_mock_mode: bool = True
    difficulty_rules: dict[str, Any] = Field(default_factory=dict)
    started_at: datetime
    completed_at: datetime | None = None
    updated_at: datetime


# --- Interrogation & Structured AI Output ---


class SuspectAIResponse(BaseModel):
    """Structured output validated before saving any suspect turn."""

    dialogue: str = Field(min_length=1, max_length=2000)
    emotion: str = Field(default="guarded", max_length=40)
    expression: str = Field(default="neutral", max_length=40)
    referenced_fact_ids: list[str] = Field(default_factory=list)
    disclosed_fact_ids: list[str] = Field(default_factory=list)
    statement_ids: list[str] = Field(default_factory=list)
    trust_delta: int = Field(default=0, ge=-20, le=20)
    stress_delta: int = Field(default=0, ge=-15, le=25)


class InterrogationRequest(BaseModel):
    suspect_id: str
    question: str = Field(min_length=1, max_length=2000)
    evidence_id: str | None = None


class PresentEvidenceRequest(BaseModel):
    suspect_id: str
    evidence_id: str
    question: str | None = Field(default=None, max_length=1000)


class ConversationMessageOut(BaseModel):
    id: str
    suspect_id: str
    sender: str
    message: str
    original_message: str | None = None
    emotion: str
    expression: str
    presented_evidence_id: str | None = None
    referenced_fact_ids: list[str] = Field(default_factory=list)
    is_pinned: bool = False
    created_at: datetime


class InterrogationResponseOut(BaseModel):
    player_message: ConversationMessageOut
    suspect_message: ConversationMessageOut
    character_state: dict[str, Any]
    detected_contradiction: dict[str, Any] | None = None
    ai_mode: str


# --- Crime Scene & Evidence ---


class DiscoverEvidenceRequest(BaseModel):
    evidence_id: str
    scene_id: str | None = None
    hotspot_id: str | None = None


class EvidenceNoteUpdate(BaseModel):
    player_note: str = Field(max_length=2000)


# --- Board, Notes, Timeline, Contradictions, Hints ---


class BoardNodeDTO(BaseModel):
    id: str | None = None
    entity_id: str
    label: str
    node_type: str
    annotation: str = ""
    is_confirmed: bool = True
    position_x: float
    position_y: float


class BoardEdgeDTO(BaseModel):
    id: str | None = None
    source_node_id: str
    target_node_id: str
    connection_type: str = "related_to"
    label: str = ""
    is_player_theory: bool = True


class EvidenceBoardDTO(BaseModel):
    nodes: list[BoardNodeDTO]
    edges: list[BoardEdgeDTO]


class NoteItemDTO(BaseModel):
    id: str | None = None
    title: str = Field(default="Field Note", max_length=160)
    category: str = Field(default="general", max_length=40)
    content: str = Field(default="", max_length=10000)
    linked_evidence_ids: list[str] = Field(default_factory=list)
    linked_suspect_ids: list[str] = Field(default_factory=list)
    is_pinned: bool = False
    updated_at: datetime | None = None


class NotesPayload(BaseModel):
    notes: list[NoteItemDTO]


class TimelineEventDTO(BaseModel):
    id: str | None = None
    event_time: str = Field(max_length=40)
    sort_order: int = 0
    event_description: str = Field(max_length=1000)
    suspect_ids: list[str] = Field(default_factory=list)
    evidence_references: list[str] = Field(default_factory=list)
    status: str = Field(default="theory", pattern="^(confirmed|theory|conflict|uncertain)$")


class TimelinePayload(BaseModel):
    events: list[TimelineEventDTO]


class HintRequest(BaseModel):
    requested_level: int | None = Field(default=None, ge=1, le=3)


class HintResponseOut(BaseModel):
    hint_level: int
    hint_text: str
    hints_used: int
    max_hints: int
    hints_remaining: int | None
    related_evidence_ids: list[str] = Field(default_factory=list)


class ContradictionOut(BaseModel):
    id: str
    title: str
    suspect_id: str
    suspect_name: str
    statement_excerpt: str
    evidence_id: str | None = None
    evidence_title: str | None = None
    confidence: str
    explanation: str


# --- Accusation & Results ---


class AccusationRequest(BaseModel):
    accused_suspect_id: str
    motive: str = Field(min_length=3, max_length=300)
    evidence_ids: list[str] = Field(default_factory=list)
    reasoning: str = Field(min_length=10, max_length=3000)
    reconstructed_summary: str = Field(default="", max_length=2000)
    confidence: int = Field(default=75, ge=0, le=100)


class ScoreBreakdownOut(BaseModel):
    culprit_score: int
    culprit_max: int = 40
    motive_score: int
    motive_max: int = 15
    evidence_score: int
    evidence_max: int = 20
    reasoning_score: int
    reasoning_max: int = 15
    timeline_score: int
    timeline_max: int = 10
    hint_penalty: int
    final_score: int
    detective_grade: str
    difficulty_multiplier: float
    base_xp: int
    achievement_bonus_xp: int
    total_xp: int


class ResultsOut(BaseModel):
    session_id: str
    case_id: str
    case_title: str
    solved_correctly: bool
    status: str
    accused_suspect: dict[str, Any]
    actual_culprit: dict[str, Any]
    player_motive: str
    actual_motive: str
    explanation: str
    required_evidence: list[dict[str, Any]]
    missed_evidence: list[dict[str, Any]]
    authoritative_timeline: list[dict[str, Any]]
    contradictions_found: list[dict[str, Any]]
    score_breakdown: ScoreBreakdownOut
    reasoning_feedback: str
    achievements_unlocked: list[AchievementOut]


# --- Leaderboard & Admin ---


class LeaderboardEntryOut(BaseModel):
    rank: int
    user_id: str
    username: str
    avatar_url: str
    detective_rank: str
    total_xp: int
    cases_solved: int
    best_score: int
    average_time_seconds: int


class AdminOverviewOut(BaseModel):
    total_users: int
    total_cases: int
    total_sessions: int
    completed_sessions: int
    solved_sessions: int
    ai_provider: str
    feature_flags: dict[str, bool]
    recent_audit_logs: list[dict[str, Any]]
