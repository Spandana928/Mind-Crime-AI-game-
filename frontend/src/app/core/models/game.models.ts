export interface User {
  id: string;
  email?: string | null;
  username: string;
  avatar_url: string;
  role: string;
  is_guest: boolean;
  email_verified: boolean;
  detective_rank: string;
  total_xp: number;
  preferred_language: 'en' | 'hi' | 'kn';
  preferred_mode: string;
  experience_level: string;
  onboarding_completed: boolean;
  created_at: string;
}

export interface AuthResponse {
  access_token: string;
  token_type: string;
  user: User;
}

export interface UserStatistics {
  cases_played: number;
  cases_solved: number;
  cases_failed: number;
  active_cases: number;
  accuracy_percentage: number;
  average_score: number;
  total_evidence_found: number;
  total_interrogations: number;
  total_xp: number;
  detective_rank: string;
  next_rank: string;
  next_rank_xp: number;
  rank_progress_pct: number;
  recent_scores: { title: string; score: number; solved: boolean }[];
  category_breakdown: { category: string; count: number }[];
}

export interface Achievement {
  id: string;
  title: string;
  description: string;
  icon: string;
  xp_reward: number;
  unlocked: boolean;
  unlocked_at?: string | null;
}

export interface CaseSummary {
  id: string;
  case_number: string;
  title: string;
  category: string;
  difficulty: string;
  location: string;
  time_period: string;
  is_curated: boolean;
  is_daily: boolean;
  is_mock_generated: boolean;
  suspect_count: number;
  evidence_count: number;
  scene_count: number;
  created_at: string;
}

export interface SuspectPublic {
  id: string;
  name: string;
  age: number;
  occupation: string;
  role_type: string;
  relationship_to_victim: string;
  personality: string;
  background: string;
  avatar_url: string;
  alibi_public: string;
  trust_level: number;
  stress_level: number;
  emotion: string;
  expression: string;
  interrogation_count: number;
  revealed_statements: string[];
}

export interface EvidencePublic {
  id: string;
  title: string;
  category: string;
  description: string;
  document_text: string;
  location_label: string;
  discovery_time_label: string;
  asset_url: string;
  is_initial: boolean;
  related_suspect_ids: string[];
  discovered: boolean;
  examined: boolean;
  player_note: string;
  discovered_at?: string | null;
}

export interface CrimeSceneHotspot {
  id: string;
  x: number;
  y: number;
  width: number;
  height: number;
  label: string;
  description: string;
  evidence_id?: string | null;
  discovered: boolean;
}

export interface CrimeScene {
  id: string;
  title: string;
  description: string;
  theme: string;
  background_asset: string;
  hotspots: CrimeSceneHotspot[];
}

export interface CaseBriefing {
  id: string;
  case_number: string;
  title: string;
  category: string;
  difficulty: string;
  location: string;
  time_period: string;
  briefing: string;
  incident_summary: string;
  victim_profile: {
    name?: string;
    age?: number;
    occupation?: string;
    details?: string;
    time_of_death_window?: string;
  };
  objectives: string[];
  is_curated: boolean;
  is_mock_generated: boolean;
  suspects: SuspectPublic[];
  initial_evidence: EvidencePublic[];
  total_evidence_count: number;
  scenes_summary: { id: string; title: string; theme: string }[];
  difficulty_rules: Record<string, unknown>;
}

export interface SessionSummary {
  id: string;
  case_id: string;
  case_title: string;
  case_number: string;
  category: string;
  difficulty: string;
  status: string;
  language: string;
  hints_used: number;
  max_hints: number;
  elapsed_time_seconds: number;
  discovered_evidence_count: number;
  total_evidence_count: number;
  interrogated_suspects_count: number;
  total_suspects_count: number;
  final_score?: number | null;
  detective_grade?: string | null;
  xp_earned: number;
  solved_correctly?: boolean | null;
  is_mock_mode: boolean;
  started_at: string;
  completed_at?: string | null;
  updated_at: string;
}

export interface ConversationMessage {
  id: string;
  suspect_id: string;
  sender: 'player' | 'suspect' | 'system';
  message: string;
  emotion: string;
  expression: string;
  presented_evidence_id?: string | null;
  referenced_fact_ids: string[];
  is_pinned: boolean;
  created_at: string;
}

export interface InterrogationResponse {
  player_message: ConversationMessage;
  suspect_message: ConversationMessage;
  character_state: {
    trust_level: number;
    stress_level: number;
    emotion: string;
    expression: string;
    interrogation_count: number;
  };
  detected_contradiction?: ContradictionItem | null;
  ai_mode: string;
}

export interface BoardNode {
  id?: string;
  entity_id: string;
  label: string;
  node_type: string;
  annotation: string;
  is_confirmed: boolean;
  position_x: number;
  position_y: number;
}

export interface BoardEdge {
  id?: string;
  source_node_id: string;
  target_node_id: string;
  connection_type: string;
  label: string;
  is_player_theory: boolean;
}

export interface EvidenceBoardData {
  nodes: BoardNode[];
  edges: BoardEdge[];
}

export interface NoteItem {
  id?: string;
  title: string;
  category: string;
  content: string;
  linked_evidence_ids: string[];
  linked_suspect_ids: string[];
  is_pinned: boolean;
  updated_at?: string;
}

export interface TimelineEvent {
  id?: string;
  event_time: string;
  sort_order: number;
  event_description: string;
  suspect_ids: string[];
  evidence_references: string[];
  status: 'confirmed' | 'theory' | 'conflict' | 'uncertain';
}

export interface ContradictionItem {
  id: string;
  title: string;
  suspect_id: string;
  suspect_name: string;
  statement_excerpt: string;
  evidence_id?: string | null;
  evidence_title?: string | null;
  confidence: string;
  explanation: string;
}

export interface HintResponse {
  hint_level: number;
  hint_text: string;
  hints_used: number;
  max_hints: number;
  hints_remaining: number | null;
  related_evidence_ids: string[];
}

export interface ResultsData {
  session_id: string;
  case_id: string;
  case_title: string;
  solved_correctly: boolean;
  status: string;
  accused_suspect: { id?: string; name?: string; occupation?: string };
  actual_culprit: { id?: string; name?: string; occupation?: string };
  player_motive: string;
  actual_motive: string;
  explanation: string;
  required_evidence: { id: string; title: string; category: string; discovered: boolean }[];
  missed_evidence: { id: string; title: string; category: string; discovered: boolean }[];
  authoritative_timeline: { time: string; event: string }[];
  contradictions_found: ContradictionItem[];
  score_breakdown: {
    culprit_score: number;
    culprit_max: number;
    motive_score: number;
    motive_max: number;
    evidence_score: number;
    evidence_max: number;
    reasoning_score: number;
    reasoning_max: number;
    timeline_score: number;
    timeline_max: number;
    hint_penalty: number;
    final_score: number;
    detective_grade: string;
    difficulty_multiplier: number;
    base_xp: number;
    achievement_bonus_xp: number;
    total_xp: number;
  };
  reasoning_feedback: string;
  achievements_unlocked: Achievement[];
}

export interface LeaderboardEntry {
  rank: number;
  user_id: string;
  username: string;
  avatar_url: string;
  detective_rank: string;
  total_xp: number;
  cases_solved: number;
  best_score: number;
  average_time_seconds: number;
}
