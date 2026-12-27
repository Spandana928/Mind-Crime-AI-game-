import uuid
from datetime import UTC, datetime

from sqlalchemy import (
    JSON,
    Boolean,
    Date,
    DateTime,
    Float,
    ForeignKey,
    Index,
    Integer,
    String,
    Text,
    UniqueConstraint,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.session import Base


def utcnow() -> datetime:
    return datetime.now(UTC)


def new_id(prefix: str = "") -> str:
    uid = uuid.uuid4().hex
    return f"{prefix}_{uid[:12]}" if prefix else uid


class User(Base):
    __tablename__ = "users"

    id: Mapped[str] = mapped_column(String(64), primary_key=True, default=lambda: new_id("usr"))
    auth_user_id: Mapped[str | None] = mapped_column(String(128), unique=True, index=True, nullable=True)
    email: Mapped[str | None] = mapped_column(String(255), unique=True, index=True, nullable=True)
    password_hash: Mapped[str | None] = mapped_column(String(255), nullable=True)
    username: Mapped[str] = mapped_column(String(80), nullable=False)
    avatar_url: Mapped[str] = mapped_column(String(500), default="detective-noir-1")
    role: Mapped[str] = mapped_column(String(20), default="player")
    is_guest: Mapped[bool] = mapped_column(Boolean, default=False)
    email_verified: Mapped[bool] = mapped_column(Boolean, default=False)
    detective_rank: Mapped[str] = mapped_column(String(60), default="Rookie")
    total_xp: Mapped[int] = mapped_column(Integer, default=0, index=True)
    preferred_language: Mapped[str] = mapped_column(String(12), default="en")
    preferred_mode: Mapped[str] = mapped_column(String(40), default="murder_mystery")
    experience_level: Mapped[str] = mapped_column(String(32), default="beginner")
    onboarding_completed: Mapped[bool] = mapped_column(Boolean, default=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow, onupdate=utcnow)

    sessions: Mapped[list["GameSession"]] = relationship(back_populates="user", cascade="all, delete-orphan")


class Case(Base):
    __tablename__ = "cases"

    id: Mapped[str] = mapped_column(String(64), primary_key=True, default=lambda: new_id("case"))
    case_number: Mapped[str] = mapped_column(String(40), default="MC-2026-001")
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    category: Mapped[str] = mapped_column(String(50), nullable=False, index=True)
    difficulty: Mapped[str] = mapped_column(String(30), nullable=False, index=True)
    briefing: Mapped[str] = mapped_column(Text, nullable=False)
    incident_summary: Mapped[str] = mapped_column(Text, default="")
    victim_profile: Mapped[dict] = mapped_column(JSON, default=dict)
    location: Mapped[str] = mapped_column(String(200), nullable=False)
    time_period: Mapped[str] = mapped_column(String(100), default="Present Day")
    objectives: Mapped[list] = mapped_column(JSON, default=list)
    public_hints_meta: Mapped[dict] = mapped_column(JSON, default=dict)
    is_curated: Mapped[bool] = mapped_column(Boolean, default=False, index=True)
    is_daily: Mapped[bool] = mapped_column(Boolean, default=False)
    is_mock_generated: Mapped[bool] = mapped_column(Boolean, default=True)
    created_by_user_id: Mapped[str | None] = mapped_column(String(64), nullable=True)
    version: Mapped[int] = mapped_column(Integer, default=1)
    generation_status: Mapped[str] = mapped_column(String(30), default="ready")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow)

    solution: Mapped["CaseSolution | None"] = relationship(
        back_populates="case", uselist=False, cascade="all, delete-orphan"
    )
    suspects: Mapped[list["Suspect"]] = relationship(back_populates="case", cascade="all, delete-orphan")
    evidence_items: Mapped[list["Evidence"]] = relationship(back_populates="case", cascade="all, delete-orphan")
    scenes: Mapped[list["CrimeScene"]] = relationship(back_populates="case", cascade="all, delete-orphan")
    relationships: Mapped[list["CaseRelationship"]] = relationship(back_populates="case", cascade="all, delete-orphan")


class CaseSolution(Base):
    """RESTRICTED TABLE: Never serialize in public endpoints before session completion/abandonment."""

    __tablename__ = "case_solutions"

    id: Mapped[str] = mapped_column(String(64), primary_key=True, default=lambda: new_id("sol"))
    case_id: Mapped[str] = mapped_column(ForeignKey("cases.id", ondelete="CASCADE"), unique=True, nullable=False)
    culprit_id: Mapped[str] = mapped_column(String(64), nullable=False)
    motive: Mapped[str] = mapped_column(String(300), nullable=False)
    motive_keywords: Mapped[list] = mapped_column(JSON, default=list)
    explanation: Mapped[str] = mapped_column(Text, nullable=False)
    required_evidence_ids: Mapped[list] = mapped_column(JSON, default=list)
    authoritative_timeline: Mapped[list] = mapped_column(JSON, default=list)
    hint_ladder: Mapped[list] = mapped_column(JSON, default=list)
    contradictions: Mapped[list] = mapped_column(JSON, default=list)
    scoring_rubric: Mapped[dict] = mapped_column(JSON, default=dict)

    case: Mapped["Case"] = relationship(back_populates="solution")


class Suspect(Base):
    __tablename__ = "suspects"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    case_id: Mapped[str] = mapped_column(ForeignKey("cases.id", ondelete="CASCADE"), nullable=False, index=True)
    name: Mapped[str] = mapped_column(String(120), nullable=False)
    age: Mapped[int] = mapped_column(Integer, default=35)
    occupation: Mapped[str] = mapped_column(String(120), nullable=False)
    role_type: Mapped[str] = mapped_column(String(20), default="suspect")  # suspect | witness
    relationship_to_victim: Mapped[str] = mapped_column(String(120), default="Associate")
    personality: Mapped[str] = mapped_column(String(255), default="")
    speaking_style: Mapped[str] = mapped_column(String(255), default="")
    background: Mapped[str] = mapped_column(Text, default="")
    avatar_url: Mapped[str] = mapped_column(String(300), default="silhouette")
    public_profile: Mapped[dict] = mapped_column(JSON, default=dict)
    private_character_data: Mapped[dict] = mapped_column(JSON, default=dict)

    case: Mapped["Case"] = relationship(back_populates="suspects")


class Evidence(Base):
    __tablename__ = "evidence"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    case_id: Mapped[str] = mapped_column(ForeignKey("cases.id", ondelete="CASCADE"), nullable=False, index=True)
    title: Mapped[str] = mapped_column(String(160), nullable=False)
    category: Mapped[str] = mapped_column(String(60), nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=False)
    document_text: Mapped[str] = mapped_column(Text, default="")
    location_label: Mapped[str] = mapped_column(String(120), default="Crime Scene")
    discovery_time_label: Mapped[str] = mapped_column(String(80), default="")
    asset_url: Mapped[str] = mapped_column(String(300), default="")
    is_initial: Mapped[bool] = mapped_column(Boolean, default=False)
    is_red_herring: Mapped[bool] = mapped_column(Boolean, default=False)
    related_suspect_ids: Mapped[list] = mapped_column(JSON, default=list)
    discovery_conditions: Mapped[dict] = mapped_column(JSON, default=dict)
    private_metadata: Mapped[dict] = mapped_column(JSON, default=dict)

    case: Mapped["Case"] = relationship(back_populates="evidence_items")


class CrimeScene(Base):
    __tablename__ = "crime_scenes"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    case_id: Mapped[str] = mapped_column(ForeignKey("cases.id", ondelete="CASCADE"), nullable=False, index=True)
    title: Mapped[str] = mapped_column(String(160), nullable=False)
    description: Mapped[str] = mapped_column(Text, default="")
    theme: Mapped[str] = mapped_column(String(60), default="mansion_study")
    background_asset: Mapped[str] = mapped_column(String(300), default="mansion-study")
    scene_configuration: Mapped[dict] = mapped_column(JSON, default=dict)

    case: Mapped["Case"] = relationship(back_populates="scenes")


class CaseRelationship(Base):
    __tablename__ = "case_relationships"

    id: Mapped[str] = mapped_column(String(64), primary_key=True, default=lambda: new_id("rel"))
    case_id: Mapped[str] = mapped_column(ForeignKey("cases.id", ondelete="CASCADE"), nullable=False, index=True)
    source_entity_id: Mapped[str] = mapped_column(String(64), nullable=False)
    target_entity_id: Mapped[str] = mapped_column(String(64), nullable=False)
    relationship_type: Mapped[str] = mapped_column(String(60), nullable=False)
    label: Mapped[str] = mapped_column(String(160), default="")
    visibility_rules: Mapped[dict] = mapped_column(JSON, default=dict)

    case: Mapped["Case"] = relationship(back_populates="relationships")


class GameSession(Base):
    __tablename__ = "game_sessions"

    id: Mapped[str] = mapped_column(String(64), primary_key=True, default=lambda: new_id("sess"))
    user_id: Mapped[str] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    case_id: Mapped[str] = mapped_column(ForeignKey("cases.id", ondelete="CASCADE"), nullable=False, index=True)
    difficulty: Mapped[str] = mapped_column(String(30), default="detective")
    status: Mapped[str] = mapped_column(String(24), default="active", index=True)  # active|paused|completed|abandoned
    language: Mapped[str] = mapped_column(String(12), default="en")
    started_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow)
    completed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    hints_used: Mapped[int] = mapped_column(Integer, default=0)
    max_hints: Mapped[int] = mapped_column(Integer, default=3)
    elapsed_time_seconds: Mapped[int] = mapped_column(Integer, default=0)
    final_score: Mapped[int | None] = mapped_column(Integer, nullable=True)
    detective_grade: Mapped[str | None] = mapped_column(String(40), nullable=True)
    xp_earned: Mapped[int] = mapped_column(Integer, default=0)
    solved_correctly: Mapped[bool | None] = mapped_column(Boolean, nullable=True)
    evaluation_feedback: Mapped[dict] = mapped_column(JSON, default=dict)
    state_version: Mapped[int] = mapped_column(Integer, default=1)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow, onupdate=utcnow)

    user: Mapped["User"] = relationship(back_populates="sessions")
    case: Mapped["Case"] = relationship()


class Conversation(Base):
    __tablename__ = "conversations"
    __table_args__ = (Index("ix_conv_session_suspect", "session_id", "suspect_id", "created_at"),)

    id: Mapped[str] = mapped_column(String(64), primary_key=True, default=lambda: new_id("msg"))
    session_id: Mapped[str] = mapped_column(ForeignKey("game_sessions.id", ondelete="CASCADE"), nullable=False)
    suspect_id: Mapped[str] = mapped_column(String(64), nullable=False)
    sender: Mapped[str] = mapped_column(String(20), nullable=False)  # player | suspect | system
    message: Mapped[str] = mapped_column(Text, nullable=False)
    emotion: Mapped[str] = mapped_column(String(40), default="neutral")
    expression: Mapped[str] = mapped_column(String(40), default="calm")
    presented_evidence_id: Mapped[str | None] = mapped_column(String(64), nullable=True)
    referenced_fact_ids: Mapped[list] = mapped_column(JSON, default=list)
    is_pinned: Mapped[bool] = mapped_column(Boolean, default=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow)


class CharacterMemory(Base):
    __tablename__ = "character_memories"
    __table_args__ = (Index("ix_mem_session_suspect", "session_id", "suspect_id"),)

    id: Mapped[str] = mapped_column(String(64), primary_key=True, default=lambda: new_id("mem"))
    session_id: Mapped[str] = mapped_column(ForeignKey("game_sessions.id", ondelete="CASCADE"), nullable=False)
    suspect_id: Mapped[str] = mapped_column(String(64), nullable=False)
    memory_type: Mapped[str] = mapped_column(String(40), default="statement")  # statement|evidence|summary|disclosure
    memory_content: Mapped[str] = mapped_column(Text, nullable=False)
    metadata_json: Mapped[dict] = mapped_column(JSON, default=dict)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow)


class CharacterState(Base):
    __tablename__ = "character_states"
    __table_args__ = (UniqueConstraint("session_id", "suspect_id", name="uq_char_state_session_suspect"),)

    id: Mapped[str] = mapped_column(String(64), primary_key=True, default=lambda: new_id("cst"))
    session_id: Mapped[str] = mapped_column(ForeignKey("game_sessions.id", ondelete="CASCADE"), nullable=False)
    suspect_id: Mapped[str] = mapped_column(String(64), nullable=False)
    trust_level: Mapped[int] = mapped_column(Integer, default=50)
    stress_level: Mapped[int] = mapped_column(Integer, default=20)
    emotion: Mapped[str] = mapped_column(String(40), default="guarded")
    expression: Mapped[str] = mapped_column(String(40), default="neutral")
    disclosed_fact_ids: Mapped[list] = mapped_column(JSON, default=list)
    presented_evidence_ids: Mapped[list] = mapped_column(JSON, default=list)
    interrogation_count: Mapped[int] = mapped_column(Integer, default=0)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow, onupdate=utcnow)


class DiscoveredEvidence(Base):
    __tablename__ = "discovered_evidence"
    __table_args__ = (UniqueConstraint("session_id", "evidence_id", name="uq_disc_ev_session_ev"),)

    id: Mapped[str] = mapped_column(String(64), primary_key=True, default=lambda: new_id("dev"))
    session_id: Mapped[str] = mapped_column(ForeignKey("game_sessions.id", ondelete="CASCADE"), nullable=False)
    evidence_id: Mapped[str] = mapped_column(String(64), nullable=False)
    examined: Mapped[bool] = mapped_column(Boolean, default=True)
    player_note: Mapped[str] = mapped_column(Text, default="")
    discovered_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow)


class InvestigationNote(Base):
    __tablename__ = "investigation_notes"

    id: Mapped[str] = mapped_column(String(64), primary_key=True, default=lambda: new_id("note"))
    session_id: Mapped[str] = mapped_column(ForeignKey("game_sessions.id", ondelete="CASCADE"), nullable=False, index=True)
    user_id: Mapped[str] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    title: Mapped[str] = mapped_column(String(160), default="Field Note")
    category: Mapped[str] = mapped_column(String(40), default="general")
    content: Mapped[str] = mapped_column(Text, default="")
    linked_evidence_ids: Mapped[list] = mapped_column(JSON, default=list)
    linked_suspect_ids: Mapped[list] = mapped_column(JSON, default=list)
    is_pinned: Mapped[bool] = mapped_column(Boolean, default=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow, onupdate=utcnow)


class EvidenceBoardNode(Base):
    __tablename__ = "evidence_board_nodes"

    id: Mapped[str] = mapped_column(String(64), primary_key=True, default=lambda: new_id("bn"))
    session_id: Mapped[str] = mapped_column(ForeignKey("game_sessions.id", ondelete="CASCADE"), nullable=False, index=True)
    entity_id: Mapped[str] = mapped_column(String(64), nullable=False)
    label: Mapped[str] = mapped_column(String(160), nullable=False)
    node_type: Mapped[str] = mapped_column(String(40), nullable=False)
    annotation: Mapped[str] = mapped_column(Text, default="")
    is_confirmed: Mapped[bool] = mapped_column(Boolean, default=True)
    position_x: Mapped[float] = mapped_column(Float, default=100.0)
    position_y: Mapped[float] = mapped_column(Float, default=100.0)


class EvidenceBoardEdge(Base):
    __tablename__ = "evidence_board_edges"

    id: Mapped[str] = mapped_column(String(64), primary_key=True, default=lambda: new_id("be"))
    session_id: Mapped[str] = mapped_column(ForeignKey("game_sessions.id", ondelete="CASCADE"), nullable=False, index=True)
    source_node_id: Mapped[str] = mapped_column(String(64), nullable=False)
    target_node_id: Mapped[str] = mapped_column(String(64), nullable=False)
    connection_type: Mapped[str] = mapped_column(String(40), default="related_to")
    label: Mapped[str] = mapped_column(String(120), default="")
    is_player_theory: Mapped[bool] = mapped_column(Boolean, default=True)


class PlayerTimelineEvent(Base):
    __tablename__ = "player_timeline_events"

    id: Mapped[str] = mapped_column(String(64), primary_key=True, default=lambda: new_id("te"))
    session_id: Mapped[str] = mapped_column(ForeignKey("game_sessions.id", ondelete="CASCADE"), nullable=False, index=True)
    event_time: Mapped[str] = mapped_column(String(40), nullable=False)
    sort_order: Mapped[int] = mapped_column(Integer, default=0)
    event_description: Mapped[str] = mapped_column(Text, nullable=False)
    suspect_ids: Mapped[list] = mapped_column(JSON, default=list)
    evidence_references: Mapped[list] = mapped_column(JSON, default=list)
    status: Mapped[str] = mapped_column(String(30), default="theory")  # confirmed|theory|conflict|uncertain


class Accusation(Base):
    __tablename__ = "accusations"

    id: Mapped[str] = mapped_column(String(64), primary_key=True, default=lambda: new_id("acc"))
    session_id: Mapped[str] = mapped_column(
        ForeignKey("game_sessions.id", ondelete="CASCADE"), unique=True, nullable=False
    )
    accused_suspect_id: Mapped[str] = mapped_column(String(64), nullable=False)
    motive: Mapped[str] = mapped_column(String(300), nullable=False)
    evidence_ids: Mapped[list] = mapped_column(JSON, default=list)
    reasoning: Mapped[str] = mapped_column(Text, nullable=False)
    reconstructed_summary: Mapped[str] = mapped_column(Text, default="")
    confidence: Mapped[int] = mapped_column(Integer, default=75)
    submitted_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow)


class Achievement(Base):
    __tablename__ = "achievements"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    title: Mapped[str] = mapped_column(String(120), nullable=False)
    description: Mapped[str] = mapped_column(String(300), nullable=False)
    icon: Mapped[str] = mapped_column(String(60), default="award")
    xp_reward: Mapped[int] = mapped_column(Integer, default=50)
    unlock_condition: Mapped[dict] = mapped_column(JSON, default=dict)


class UserAchievement(Base):
    __tablename__ = "user_achievements"
    __table_args__ = (UniqueConstraint("user_id", "achievement_id", name="uq_user_achievement"),)

    id: Mapped[str] = mapped_column(String(64), primary_key=True, default=lambda: new_id("uach"))
    user_id: Mapped[str] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    achievement_id: Mapped[str] = mapped_column(ForeignKey("achievements.id", ondelete="CASCADE"), nullable=False)
    unlocked_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow)


class DailyChallenge(Base):
    __tablename__ = "daily_challenges"

    id: Mapped[str] = mapped_column(String(64), primary_key=True, default=lambda: new_id("daily"))
    case_id: Mapped[str] = mapped_column(ForeignKey("cases.id", ondelete="CASCADE"), nullable=False)
    challenge_date: Mapped[datetime] = mapped_column(Date, unique=True, nullable=False, index=True)
    status: Mapped[str] = mapped_column(String(20), default="active")


class XPTransaction(Base):
    __tablename__ = "xp_transactions"

    id: Mapped[str] = mapped_column(String(64), primary_key=True, default=lambda: new_id("xp"))
    user_id: Mapped[str] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    session_id: Mapped[str | None] = mapped_column(String(64), nullable=True)
    amount: Mapped[int] = mapped_column(Integer, nullable=False)
    reason: Mapped[str] = mapped_column(String(160), nullable=False)
    idempotency_key: Mapped[str] = mapped_column(String(160), unique=True, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow)


class AuditLog(Base):
    __tablename__ = "audit_logs"

    id: Mapped[str] = mapped_column(String(64), primary_key=True, default=lambda: new_id("aud"))
    user_id: Mapped[str | None] = mapped_column(String(64), nullable=True, index=True)
    action: Mapped[str] = mapped_column(String(80), nullable=False, index=True)
    resource_type: Mapped[str] = mapped_column(String(60), default="")
    resource_id: Mapped[str] = mapped_column(String(64), default="")
    details: Mapped[dict] = mapped_column(JSON, default=dict)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow)


class LocalizedContent(Base):
    """Cache for translated/simplified player-visible content. Never mutates canonical case data."""

    __tablename__ = "localized_contents"

    id: Mapped[str] = mapped_column(String(64), primary_key=True, default=lambda: new_id("loc"))
    cache_key: Mapped[str] = mapped_column(String(240), unique=True, nullable=False, index=True)
    entity_type: Mapped[str] = mapped_column(String(40), nullable=False, index=True)
    entity_id: Mapped[str] = mapped_column(String(120), nullable=False, index=True)
    language: Mapped[str] = mapped_column(String(12), nullable=False, index=True)
    content_version: Mapped[int] = mapped_column(Integer, default=1)
    payload: Mapped[dict] = mapped_column(JSON, default=dict)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow, onupdate=utcnow)


class CaseFingerprint(Base):
    """Canonical fingerprint stored for multi-level duplicate mystery prevention across languages."""

    __tablename__ = "case_fingerprints"

    id: Mapped[str] = mapped_column(String(64), primary_key=True, default=lambda: new_id("cfp"))
    case_id: Mapped[str] = mapped_column(ForeignKey("cases.id", ondelete="CASCADE"), unique=True, nullable=False)
    category: Mapped[str] = mapped_column(String(50), nullable=False, index=True)
    normalized_title: Mapped[str] = mapped_column(String(220), nullable=False, index=True)
    story_summary: Mapped[str] = mapped_column(Text, default="")
    story_hash: Mapped[str] = mapped_column(String(64), nullable=False, index=True)
    incident_type: Mapped[str] = mapped_column(String(100), default="")
    location_type: Mapped[str] = mapped_column(String(120), default="")
    motive_type: Mapped[str] = mapped_column(String(120), default="")
    relationship_pattern: Mapped[str] = mapped_column(String(240), default="")
    evidence_pattern: Mapped[str] = mapped_column(String(240), default="")
    solution_pattern: Mapped[str] = mapped_column(String(240), default="")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow)


class GeneratedAsset(Base):
    """Cache for generated crime-scene illustrations and character portraits."""

    __tablename__ = "generated_assets"

    id: Mapped[str] = mapped_column(String(64), primary_key=True, default=lambda: new_id("ast"))
    cache_key: Mapped[str] = mapped_column(String(240), unique=True, nullable=False, index=True)
    asset_type: Mapped[str] = mapped_column(String(40), nullable=False, index=True)  # scene | character
    case_id: Mapped[str] = mapped_column(String(64), nullable=False, index=True)
    entity_id: Mapped[str] = mapped_column(String(100), nullable=False)
    asset_url: Mapped[str] = mapped_column(String(500), nullable=False)
    provider: Mapped[str] = mapped_column(String(40), default="local")
    prompt_used: Mapped[str] = mapped_column(Text, default="")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow)
