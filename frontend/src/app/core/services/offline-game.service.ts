import { Injectable, inject } from '@angular/core';
import {
  Achievement,
  CaseBriefing,
  CaseSummary,
  ContradictionItem,
  ConversationMessage,
  CrimeScene,
  EvidenceBoardData,
  EvidencePublic,
  HintResponse,
  InterrogationResponse,
  LeaderboardEntry,
  NoteItem,
  ResultsData,
  SessionSummary,
  SuspectPublic,
  TimelineEvent,
  UserStatistics,
} from '../models/game.models';
import { I18nService } from './i18n.service';
import { OFFLINE_CURATED_CASES, OfflineCaseDef, OfflineLang } from './offline-cases.data';
import { generateOfflineProceduralCase } from './offline-generator';
import { OfflineStorageService } from './offline-storage.service';

interface StoredOfflineSession {
  id: string;
  case_id: string;
  difficulty: string;
  status: 'active' | 'completed' | 'abandoned';
  language: OfflineLang;
  hints_used: number;
  max_hints: number;
  discovered_evidence_ids: string[];
  evidence_notes: Record<string, string>;
  conversations: Record<string, ConversationMessage[]>;
  suspect_states: Record<string, { trust_level: number; stress_level: number; emotion: string; expression: string; count: number }>;
  board: EvidenceBoardData;
  notes: NoteItem[];
  timeline: TimelineEvent[];
  final_score?: number | null;
  detective_grade?: string | null;
  xp_earned: number;
  solved_correctly?: boolean | null;
  results?: ResultsData | null;
  started_at: string;
  completed_at?: string | null;
  updated_at: string;
}

const CASES_KEY = 'generated_cases';
const SESSIONS_KEY = 'sessions';
const XP_KEY = 'total_xp';

const MAX_HINTS: Record<string, number> = { rookie: 99, detective: 3, expert: 1, legendary: 0 };
const MULT: Record<string, number> = { rookie: 1, detective: 1.5, expert: 2, legendary: 3 };

@Injectable({ providedIn: 'root' })
export class OfflineGameService {
  private readonly store = inject(OfflineStorageService);
  private readonly i18n = inject(I18nService);

  private lang(): OfflineLang {
    const l = this.i18n.lang();
    return l === 'hi' || l === 'kn' ? l : 'en';
  }

  private allCases(): OfflineCaseDef[] {
    const generated = this.store.read<OfflineCaseDef[]>(CASES_KEY, []);
    return [...OFFLINE_CURATED_CASES, ...generated];
  }

  private findCase(caseId: string): OfflineCaseDef {
    const found = this.allCases().find((c) => c.id === caseId);
    if (!found) throw new Error('Offline case file not found.');
    return found;
  }

  private readSessions(): StoredOfflineSession[] {
    return this.store.read<StoredOfflineSession[]>(SESSIONS_KEY, []);
  }

  private writeSessions(list: StoredOfflineSession[]): void {
    this.store.write(SESSIONS_KEY, list);
  }

  private getSessionOrThrow(sessionId: string): StoredOfflineSession {
    const sess = this.readSessions().find((s) => s.id === sessionId);
    if (!sess) throw new Error('Saved offline investigation not found.');
    return sess;
  }

  private saveSession(sess: StoredOfflineSession): void {
    sess.updated_at = new Date().toISOString();
    const list = this.readSessions();
    const idx = list.findIndex((s) => s.id === sess.id);
    if (idx >= 0) list[idx] = sess;
    else list.unshift(sess);
    this.writeSessions(list);
  }

  isOfflineId(id: string | undefined | null): boolean {
    return Boolean(id && id.startsWith('offline_'));
  }

  listCases(category?: string, difficulty?: string): CaseSummary[] {
    const l = this.lang();
    return this.allCases()
      .filter((c) => (!category || c.category === category) && (!difficulty || c.difficulty === difficulty))
      .map((c) => ({
        id: c.id,
        case_number: c.case_number,
        title: c.title[l] || c.title.en,
        category: c.category,
        difficulty: c.difficulty,
        location: c.location[l] || c.location.en,
        time_period: c.time_period,
        is_curated: c.is_curated,
        is_daily: c.is_daily,
        is_mock_generated: c.is_mock_generated,
        suspect_count: c.suspects.length,
        evidence_count: c.evidence.length,
        scene_count: c.scenes.length,
        created_at: new Date().toISOString(),
      }));
  }

  getBriefing(caseId: string): CaseBriefing {
    const c = this.findCase(caseId);
    const l = this.lang();
    return {
      id: c.id,
      case_number: c.case_number,
      title: c.title[l] || c.title.en,
      category: c.category,
      difficulty: c.difficulty,
      location: c.location[l] || c.location.en,
      time_period: c.time_period,
      briefing: c.briefing[l] || c.briefing.en,
      incident_summary: c.incident_summary[l] || c.incident_summary.en,
      victim_profile: c.victim_profile,
      objectives: c.objectives[l] || c.objectives.en,
      is_curated: c.is_curated,
      is_mock_generated: c.is_mock_generated,
      suspects: c.suspects.map((s) => ({
        id: s.id,
        name: s.name,
        age: s.age,
        occupation: s.occupation,
        role_type: s.role_type,
        relationship_to_victim: s.relationship_to_victim,
        personality: s.personality,
        background: s.background,
        avatar_url: s.avatar_url,
        alibi_public: s.alibi_public[l] || s.alibi_public.en,
        trust_level: 50,
        stress_level: 20,
        emotion: 'guarded',
        expression: 'neutral',
        interrogation_count: 0,
        revealed_statements: [],
      })),
      initial_evidence: c.evidence
        .filter((e) => e.is_initial)
        .map((e) => ({
          id: e.id,
          title: e.title[l] || e.title.en,
          category: e.category,
          description: e.description[l] || e.description.en,
          document_text: e.document_text,
          location_label: e.location_label,
          discovery_time_label: e.discovery_time_label,
          asset_url: '',
          is_initial: e.is_initial,
          related_suspect_ids: e.related_suspect_ids,
          discovered: true,
          examined: false,
          player_note: '',
        })),
      total_evidence_count: c.evidence.length,
      scenes_summary: c.scenes.map((sc) => ({ id: sc.id, title: sc.title[l] || sc.title.en, theme: sc.theme })),
      difficulty_rules: { mode: 'offline-procedural', max_hints: MAX_HINTS[c.difficulty] ?? 3 },
    };
  }

  generateCase(payload: { category: string; difficulty: string; language?: string; suspect_count?: number }): CaseBriefing {
    const generated = this.store.read<OfflineCaseDef[]>(CASES_KEY, []);
    const l = (payload.language === 'hi' || payload.language === 'kn' ? payload.language : this.lang()) as OfflineLang;
    const newCase = generateOfflineProceduralCase({
      category: payload.category,
      difficulty: payload.difficulty,
      language: l,
      existingTitles: this.allCases().map((c) => c.title.en),
      suspectCount: payload.suspect_count,
    });
    generated.unshift(newCase);
    this.store.write(CASES_KEY, generated.slice(0, 20));
    return this.getBriefing(newCase.id);
  }

  getDailyChallenge(): { challenge_date: string; case: CaseBriefing; completed_by_user: boolean } {
    const today = new Date().toISOString().slice(0, 10);
    const done = this.readSessions().some((s) => s.case_id === 'offline_midnight_mansion' && s.status === 'completed');
    return { challenge_date: today, case: this.getBriefing('offline_midnight_mansion'), completed_by_user: done };
  }

  private toSummary(sess: StoredOfflineSession): SessionSummary {
    const c = this.findCase(sess.case_id);
    const l = this.lang();
    const interCount = Object.values(sess.conversations).filter((arr) => arr.some((m) => m.sender === 'player')).length;
    return {
      id: sess.id,
      case_id: c.id,
      case_title: c.title[l] || c.title.en,
      case_number: c.case_number,
      category: c.category,
      difficulty: sess.difficulty,
      status: sess.status,
      language: sess.language,
      hints_used: sess.hints_used,
      max_hints: sess.max_hints,
      elapsed_time_seconds: Math.max(0, Math.floor((Date.now() - new Date(sess.started_at).getTime()) / 1000)),
      discovered_evidence_count: sess.discovered_evidence_ids.length,
      total_evidence_count: c.evidence.length,
      interrogated_suspects_count: interCount,
      total_suspects_count: c.suspects.length,
      final_score: sess.final_score ?? null,
      detective_grade: sess.detective_grade ?? null,
      xp_earned: sess.xp_earned,
      solved_correctly: sess.solved_correctly ?? null,
      is_mock_mode: true,
      started_at: sess.started_at,
      completed_at: sess.completed_at ?? null,
      updated_at: sess.updated_at,
    };
  }

  createSession(caseId: string, difficulty?: string, language?: string): SessionSummary {
    const c = this.findCase(caseId);
    const diff = difficulty || c.difficulty;
    const l = (language === 'hi' || language === 'kn' ? language : this.lang()) as OfflineLang;
    const now = new Date().toISOString();
    const sess: StoredOfflineSession = {
      id: `offline_sess_${Date.now().toString(36)}`,
      case_id: c.id,
      difficulty: diff,
      status: 'active',
      language: l,
      hints_used: 0,
      max_hints: MAX_HINTS[diff] ?? 3,
      discovered_evidence_ids: c.evidence.filter((e) => e.is_initial).map((e) => e.id),
      evidence_notes: {},
      conversations: {},
      suspect_states: {},
      board: { nodes: [], edges: [] },
      notes: [],
      timeline: [],
      xp_earned: 0,
      started_at: now,
      updated_at: now,
    };
    this.saveSession(sess);
    return this.toSummary(sess);
  }

  listSessions(): SessionSummary[] {
    return this.readSessions()
      .filter((s) => this.allCases().some((c) => c.id === s.case_id))
      .map((s) => this.toSummary(s));
  }

  getSession(sessionId: string): SessionSummary {
    return this.toSummary(this.getSessionOrThrow(sessionId));
  }

  updateSessionLanguage(sessionId: string, language: string): SessionSummary {
    const sess = this.getSessionOrThrow(sessionId);
    sess.language = language === 'hi' || language === 'kn' ? language : 'en';
    this.saveSession(sess);
    return this.toSummary(sess);
  }

  abandonSession(sessionId: string): SessionSummary {
    const sess = this.getSessionOrThrow(sessionId);
    sess.status = 'abandoned';
    sess.completed_at = new Date().toISOString();
    this.saveSession(sess);
    return this.toSummary(sess);
  }

  getSuspects(sessionId: string): SuspectPublic[] {
    const sess = this.getSessionOrThrow(sessionId);
    const c = this.findCase(sess.case_id);
    const l = this.lang();
    return c.suspects.map((s) => {
      const st = sess.suspect_states[s.id] || { trust_level: 50, stress_level: 20, emotion: 'guarded', expression: 'neutral', count: 0 };
      const msgs = (sess.conversations[s.id] || []).filter((m) => m.sender === 'suspect').map((m) => m.message).slice(-5);
      return {
        id: s.id,
        name: s.name,
        age: s.age,
        occupation: s.occupation,
        role_type: s.role_type,
        relationship_to_victim: s.relationship_to_victim,
        personality: s.personality,
        background: s.background,
        avatar_url: s.avatar_url,
        alibi_public: s.alibi_public[l] || s.alibi_public.en,
        trust_level: st.trust_level,
        stress_level: st.stress_level,
        emotion: st.emotion,
        expression: st.expression,
        interrogation_count: st.count,
        revealed_statements: msgs,
      };
    });
  }

  getConversation(sessionId: string, suspectId: string): ConversationMessage[] {
    const sess = this.getSessionOrThrow(sessionId);
    return sess.conversations[suspectId] || [];
  }

  interrogate(sessionId: string, suspectId: string, question: string, evidenceId?: string): InterrogationResponse {
    const sess = this.getSessionOrThrow(sessionId);
    const c = this.findCase(sess.case_id);
    const l = this.lang();
    const s = c.suspects.find((x) => x.id === suspectId);
    if (!s) throw new Error('Suspect not found.');

    const q = (question || '').trim() || 'Tell me what happened.';
    const ql = q.toLowerCase();
    const st = sess.suspect_states[s.id] || { trust_level: 50, stress_level: 20, emotion: 'guarded', expression: 'neutral', count: 0 };
    let reply = '';
    let emotion = st.emotion;
    let expression = st.expression;
    let detected: ContradictionItem | null = null;

    if (evidenceId && s.reveal_on_evidence[evidenceId]) {
      reply = s.reveal_on_evidence[evidenceId][l] || s.reveal_on_evidence[evidenceId].en;
      st.stress_level = Math.min(100, st.stress_level + (s.is_culprit ? 20 : 4));
      st.trust_level = Math.max(0, st.trust_level + (s.is_culprit ? -10 : 8));
      emotion = s.is_culprit ? 'shaken' : 'cooperative';
      expression = s.is_culprit ? 'stressed' : 'surprised';
      const con = c.solution.contradictions.find((x) => x.suspect_id === s.id && x.evidence_id === evidenceId);
      if (con) {
        detected = {
          id: con.id,
          title: con.title,
          suspect_id: s.id,
          suspect_name: s.name,
          statement_excerpt: con.statement_excerpt,
          evidence_id: evidenceId,
          evidence_title: c.evidence.find((e) => e.id === evidenceId)?.title[l] || evidenceId,
          confidence: 'proven',
          explanation: con.explanation[l] || con.explanation.en,
        };
      }
    } else if (evidenceId) {
      reply =
        l === 'hi'
          ? 'मैंने यह सबूत देखा, लेकिन इससे मेरे ऊपर कुछ साबित नहीं होता।'
          : l === 'kn'
          ? 'ನಾನು ಈ ಸಾಕ್ಷ್ಯ ನೋಡಿದೆ, ಆದರೆ ಇದರಿಂದ ನನ್ನ ತಪ್ಪು ಸಾಬೀತಾಗುವುದಿಲ್ಲ.'
          : s.is_culprit
          ? 'That clue does not prove I did anything wrong.'
          : 'I saw that item too, but I only know what I told you.';
      st.stress_level = Math.min(100, st.stress_level + 4);
    } else if (/where|alibi|time|left|leave|night|कहाँ|समय|ಎಲ್ಲಿ|ಸಮಯ/.test(ql)) {
      reply = s.alibi_public[l] || s.alibi_public.en;
      emotion = 'defensive';
    } else if (/money|why|fight|argu|motive|पैसे|बहस|ಹಣ|ಜಗಳ/.test(ql)) {
      reply =
        l === 'hi'
          ? 'हां, थोड़ी बहस हुई थी, पर सिर्फ बहस का मतलब अपराध नहीं होता।'
          : l === 'kn'
          ? 'ಹೌದು, ಸ್ವಲ್ಪ ವಾಗ್ವಾದ ಆಯಿತು, ಆದರೆ ನಾನು ಯಾರಿಗೂ ಹಾನಿ ಮಾಡಿಲ್ಲ.'
          : 'There was an argument earlier, yes — but I did not hurt anyone.';
      st.stress_level = Math.min(100, st.stress_level + 8);
      emotion = 'nervous';
    } else if (/see|saw|hear|heard|who|देखा|सुना|ಕಂಡ|ಕೇಳ/.test(ql)) {
      reply = s.known_facts[st.count % s.known_facts.length] || (s.alibi_public[l] || s.alibi_public.en);
      emotion = 'cooperative';
    } else {
      reply =
        l === 'hi'
          ? `मैं ${s.name} हूं। कोई सीधा सवाल पूछें या मुझे सबूत दिखाएं। (ऑफ़लाइन मोड)`
          : l === 'kn'
          ? `ನಾನು ${s.name}. ನೇರ ಪ್ರಶ್ನೆ ಕೇಳಿ ಅಥವಾ ಸಾಕ್ಷ್ಯ ತೋರಿಸಿ. (ಆಫ್‌ಲೈನ್ ಮೋಡ್)`
          : `I am ${s.name}. Ask me where I was, what I saw, or show me a clue.`;
    }

    st.count += 1;
    st.emotion = emotion;
    st.expression = expression;
    sess.suspect_states[s.id] = st;

    const now = new Date().toISOString();
    const playerMsg: ConversationMessage = {
      id: `off_m_${Date.now()}_p`,
      suspect_id: s.id,
      sender: 'player',
      message: q,
      emotion: 'neutral',
      expression: 'neutral',
      presented_evidence_id: evidenceId ?? null,
      referenced_fact_ids: [],
      is_pinned: false,
      created_at: now,
    };
    const suspectMsg: ConversationMessage = {
      id: `off_m_${Date.now()}_s`,
      suspect_id: s.id,
      sender: 'suspect',
      message: reply,
      emotion,
      expression,
      presented_evidence_id: evidenceId ?? null,
      referenced_fact_ids: [],
      is_pinned: false,
      created_at: now,
    };
    sess.conversations[s.id] = [...(sess.conversations[s.id] || []), playerMsg, suspectMsg];
    this.saveSession(sess);

    return {
      player_message: playerMsg,
      suspect_message: suspectMsg,
      character_state: {
        trust_level: st.trust_level,
        stress_level: st.stress_level,
        emotion: st.emotion,
        expression: st.expression,
        interrogation_count: st.count,
      },
      detected_contradiction: detected,
      ai_mode: 'offline-rule-based',
    };
  }

  getScenes(sessionId: string): CrimeScene[] {
    const sess = this.getSessionOrThrow(sessionId);
    const c = this.findCase(sess.case_id);
    const l = this.lang();
    return c.scenes.map((sc) => ({
      id: sc.id,
      title: sc.title[l] || sc.title.en,
      description: sc.description[l] || sc.description.en,
      theme: sc.theme,
      background_asset: sc.background_asset,
      hotspots: sc.hotspots.map((hs) => ({
        id: hs.id,
        x: hs.x,
        y: hs.y,
        width: hs.width,
        height: hs.height,
        label: hs.label[l] || hs.label.en,
        description: hs.description[l] || hs.description.en,
        evidence_id: hs.evidence_id,
        discovered: sess.discovered_evidence_ids.includes(hs.evidence_id),
      })),
    }));
  }

  getEvidence(sessionId: string): EvidencePublic[] {
    const sess = this.getSessionOrThrow(sessionId);
    const c = this.findCase(sess.case_id);
    const l = this.lang();
    return c.evidence
      .filter((e) => sess.discovered_evidence_ids.includes(e.id))
      .map((e) => ({
        id: e.id,
        title: e.title[l] || e.title.en,
        category: e.category,
        description: e.description[l] || e.description.en,
        document_text: e.document_text,
        location_label: e.location_label,
        discovery_time_label: e.discovery_time_label,
        asset_url: '',
        is_initial: e.is_initial,
        related_suspect_ids: e.related_suspect_ids,
        discovered: true,
        examined: true,
        player_note: sess.evidence_notes[e.id] || '',
      }));
  }

  discoverEvidence(sessionId: string, evidenceId: string): EvidencePublic {
    const sess = this.getSessionOrThrow(sessionId);
    const c = this.findCase(sess.case_id);
    const e = c.evidence.find((x) => x.id === evidenceId);
    if (!e) throw new Error('Evidence not found.');
    if (!sess.discovered_evidence_ids.includes(e.id)) {
      sess.discovered_evidence_ids.push(e.id);
      this.saveSession(sess);
    }
    return this.getEvidence(sessionId).find((x) => x.id === e.id)!;
  }

  updateEvidenceNote(sessionId: string, evidenceId: string, note: string): EvidencePublic {
    const sess = this.getSessionOrThrow(sessionId);
    sess.evidence_notes[evidenceId] = note;
    this.saveSession(sess);
    return this.getEvidence(sessionId).find((x) => x.id === evidenceId)!;
  }

  getBoard(sessionId: string): EvidenceBoardData {
    return this.getSessionOrThrow(sessionId).board;
  }

  saveBoard(sessionId: string, data: EvidenceBoardData): EvidenceBoardData {
    const sess = this.getSessionOrThrow(sessionId);
    sess.board = data;
    this.saveSession(sess);
    return data;
  }

  getNotes(sessionId: string): { notes: NoteItem[] } {
    return { notes: this.getSessionOrThrow(sessionId).notes };
  }

  saveNotes(sessionId: string, notes: NoteItem[]): { notes: NoteItem[] } {
    const sess = this.getSessionOrThrow(sessionId);
    sess.notes = notes;
    this.saveSession(sess);
    return { notes };
  }

  getTimeline(sessionId: string): { events: TimelineEvent[] } {
    return { events: this.getSessionOrThrow(sessionId).timeline };
  }

  saveTimeline(sessionId: string, events: TimelineEvent[]): { events: TimelineEvent[] } {
    const sess = this.getSessionOrThrow(sessionId);
    sess.timeline = events;
    this.saveSession(sess);
    return { events };
  }

  analyzeContradictions(sessionId: string): ContradictionItem[] {
    const sess = this.getSessionOrThrow(sessionId);
    const c = this.findCase(sess.case_id);
    const l = this.lang();
    return c.solution.contradictions
      .filter((con) => sess.discovered_evidence_ids.includes(con.evidence_id))
      .map((con) => ({
        id: con.id,
        title: con.title,
        suspect_id: con.suspect_id,
        suspect_name: c.suspects.find((s) => s.id === con.suspect_id)?.name || con.suspect_id,
        statement_excerpt: con.statement_excerpt,
        evidence_id: con.evidence_id,
        evidence_title: c.evidence.find((e) => e.id === con.evidence_id)?.title[l] || con.evidence_id,
        confidence: 'proven',
        explanation: con.explanation[l] || con.explanation.en,
      }));
  }

  requestHint(sessionId: string, requestedLevel?: number): HintResponse {
    const sess = this.getSessionOrThrow(sessionId);
    const c = this.findCase(sess.case_id);
    const l = this.lang();
    if (sess.hints_used >= sess.max_hints) {
      throw new Error('No hints remaining for this difficulty.');
    }
    const level = Math.min(c.solution.hint_ladder.length, requestedLevel || sess.hints_used + 1);
    const h = c.solution.hint_ladder[Math.max(0, level - 1)];
    sess.hints_used += 1;
    this.saveSession(sess);
    return {
      hint_level: h.level,
      hint_text: h.text[l] || h.text.en,
      hints_used: sess.hints_used,
      max_hints: sess.max_hints,
      hints_remaining: Math.max(0, sess.max_hints - sess.hints_used),
      related_evidence_ids: h.related_evidence_ids,
    };
  }

  submitAccusation(
    sessionId: string,
    payload: { accused_suspect_id: string; motive: string; evidence_ids: string[]; reasoning: string }
  ): ResultsData {
    const sess = this.getSessionOrThrow(sessionId);
    const c = this.findCase(sess.case_id);
    const l = this.lang();
    const solved = payload.accused_suspect_id === c.solution.culprit_id;
    const culpritScore = solved ? 40 : 0;
    const mLower = (payload.motive || '').toLowerCase();
    const kwHits = c.solution.motive_keywords.filter((k) => mLower.includes(k)).length;
    const motiveScore = Math.min(20, kwHits * 7 + (solved && mLower.length > 5 ? 6 : 0));
    const reqSet = new Set(c.solution.required_evidence_ids);
    const matched = payload.evidence_ids.filter((id) => reqSet.has(id)).length;
    const evidenceScore = Math.round((matched / Math.max(1, reqSet.size)) * 25);
    const reasoningScore = Math.min(10, Math.floor((payload.reasoning || '').trim().length / 12));
    const timelineScore = Math.min(5, sess.timeline.length * 2);
    const hintPenalty = Math.min(15, sess.hints_used * 5);
    const finalScore = Math.max(0, Math.min(100, culpritScore + motiveScore + evidenceScore + reasoningScore + timelineScore - hintPenalty));
    const grade = finalScore >= 90 ? 'S' : finalScore >= 75 ? 'A' : finalScore >= 60 ? 'B' : finalScore >= 40 ? 'C' : 'D';
    const mult = MULT[sess.difficulty] ?? 1;
    const xp = Math.round((solved ? 100 + finalScore : 25) * mult);

    const accused = c.suspects.find((s) => s.id === payload.accused_suspect_id);
    const actual = c.suspects.find((s) => s.id === c.solution.culprit_id)!;
    const results: ResultsData = {
      session_id: sess.id,
      case_id: c.id,
      case_title: c.title[l] || c.title.en,
      solved_correctly: solved,
      status: 'completed',
      accused_suspect: { id: accused?.id, name: accused?.name, occupation: accused?.occupation },
      actual_culprit: { id: actual.id, name: actual.name, occupation: actual.occupation },
      player_motive: payload.motive,
      actual_motive: c.solution.motive[l] || c.solution.motive.en,
      explanation: c.solution.explanation[l] || c.solution.explanation.en,
      required_evidence: c.evidence
        .filter((e) => reqSet.has(e.id))
        .map((e) => ({ id: e.id, title: e.title[l] || e.title.en, category: e.category, discovered: sess.discovered_evidence_ids.includes(e.id) })),
      missed_evidence: c.evidence
        .filter((e) => !sess.discovered_evidence_ids.includes(e.id))
        .map((e) => ({ id: e.id, title: e.title[l] || e.title.en, category: e.category, discovered: false })),
      authoritative_timeline: c.solution.authoritative_timeline,
      contradictions_found: this.analyzeContradictions(sessionId),
      score_breakdown: {
        culprit_score: culpritScore,
        culprit_max: 40,
        motive_score: motiveScore,
        motive_max: 20,
        evidence_score: evidenceScore,
        evidence_max: 25,
        reasoning_score: reasoningScore,
        reasoning_max: 10,
        timeline_score: timelineScore,
        timeline_max: 5,
        hint_penalty: hintPenalty,
        final_score: finalScore,
        detective_grade: grade,
        difficulty_multiplier: mult,
        base_xp: xp,
        achievement_bonus_xp: 0,
        total_xp: xp,
      },
      reasoning_feedback: solved
        ? 'Solved in Offline Mode! Your saved score is stored locally on this device.'
        : 'Not quite right — review the solution explanation and try another offline mystery.',
      achievements_unlocked: [],
    };

    sess.status = 'completed';
    sess.solved_correctly = solved;
    sess.final_score = finalScore;
    sess.detective_grade = grade;
    sess.xp_earned = xp;
    sess.results = results;
    sess.completed_at = new Date().toISOString();
    this.saveSession(sess);

    const totalXp = this.store.read<number>(XP_KEY, 0) + xp;
    this.store.write(XP_KEY, totalXp);
    return results;
  }

  getResults(sessionId: string): ResultsData {
    const sess = this.getSessionOrThrow(sessionId);
    if (!sess.results) throw new Error('Results are not available yet.');
    return sess.results;
  }

  getStatistics(): UserStatistics {
    const sessions = this.readSessions();
    const completed = sessions.filter((s) => s.status === 'completed');
    const solved = completed.filter((s) => s.solved_correctly);
    const failed = completed.filter((s) => !s.solved_correctly);
    const xp = this.store.read<number>(XP_KEY, 0);
    const avg = completed.length ? Math.round(completed.reduce((a, s) => a + (s.final_score || 0), 0) / completed.length) : 0;
    const totalEv = sessions.reduce((a, s) => a + s.discovered_evidence_ids.length, 0);
    const totalInt = sessions.reduce(
      (a, s) => a + Object.values(s.conversations).reduce((b, arr) => b + arr.filter((m) => m.sender === 'player').length, 0),
      0
    );
    return {
      cases_played: sessions.length,
      cases_solved: solved.length,
      cases_failed: failed.length,
      active_cases: sessions.filter((s) => s.status === 'active').length,
      accuracy_percentage: completed.length ? Math.round((solved.length / completed.length) * 100) : 0,
      average_score: avg,
      total_evidence_found: totalEv,
      total_interrogations: totalInt,
      total_xp: xp,
      detective_rank: xp >= 500 ? 'Senior Inspector' : xp >= 200 ? 'Detective' : 'Junior Detective',
      next_rank: xp >= 500 ? 'Master Sleuth' : xp >= 200 ? 'Senior Inspector' : 'Detective',
      next_rank_xp: xp >= 500 ? 1000 : xp >= 200 ? 500 : 200,
      rank_progress_pct: Math.min(100, Math.round((xp / (xp >= 500 ? 1000 : xp >= 200 ? 500 : 200)) * 100)),
      recent_scores: completed.slice(0, 6).map((s) => ({
        title: this.allCases().find((c) => c.id === s.case_id)?.title[this.lang()] || s.case_id,
        score: s.final_score || 0,
        solved: Boolean(s.solved_correctly),
      })),
      category_breakdown: [],
    };
  }

  getAchievements(): Achievement[] {
    const solved = this.readSessions().some((s) => s.solved_correctly);
    return [
      {
        id: 'off_first_case',
        title: 'Offline Sleuth',
        description: 'Solve a mystery completely offline on your device.',
        icon: '🔍',
        xp_reward: 50,
        unlocked: solved,
      },
    ];
  }

  getLeaderboard(): LeaderboardEntry[] {
    const stats = this.getStatistics();
    return [
      {
        rank: 1,
        user_id: 'offline_guest',
        username: 'Offline Detective (Local)',
        avatar_url: 'michael-carter',
        detective_rank: stats.detective_rank,
        total_xp: stats.total_xp,
        cases_solved: stats.cases_solved,
        best_score: Math.max(0, ...stats.recent_scores.map((r) => r.score)),
        average_time_seconds: 0,
      },
    ];
  }
}
