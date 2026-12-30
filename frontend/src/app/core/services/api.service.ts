import { Injectable, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { firstValueFrom } from 'rxjs';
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
import { getApiBaseUrl } from './api-config';
import { AuthService } from './auth.service';
import { BackendStatusService } from './backend-status.service';
import { I18nService } from './i18n.service';
import { OfflineGameService } from './offline-game.service';

@Injectable({ providedIn: 'root' })
export class ApiService {
  private readonly http = inject(HttpClient);
  private readonly auth = inject(AuthService);
  private readonly i18n = inject(I18nService);
  private readonly backendStatus = inject(BackendStatusService);
  private readonly offline = inject(OfflineGameService);

  private get base(): string {
    return getApiBaseUrl();
  }

  private useOffline(id?: string): boolean {
    if (id && this.offline.isOfflineId(id)) return true;
    return this.backendStatus.offlineMode() || !this.base;
  }

  private langParam(): Record<string, string> {
    return { lang: this.i18n.lang() };
  }

  getStatistics(): Promise<UserStatistics> {
    if (this.useOffline() || this.auth.isOfflineGuest()) return Promise.resolve(this.offline.getStatistics());
    return firstValueFrom(this.http.get<UserStatistics>(`${this.base}/users/me/statistics`, { params: this.langParam() }));
  }

  getAchievements(): Promise<Achievement[]> {
    if (this.useOffline() || this.auth.isOfflineGuest()) return Promise.resolve(this.offline.getAchievements());
    return firstValueFrom(this.http.get<Achievement[]>(`${this.base}/users/me/achievements`, { params: this.langParam() }));
  }

  async listCases(category?: string, difficulty?: string): Promise<CaseSummary[]> {
    if (this.useOffline()) return this.offline.listCases(category, difficulty);
    const params: Record<string, string> = { ...this.langParam() };
    if (category) params['category'] = category;
    if (difficulty) params['difficulty'] = difficulty;
    try {
      return await firstValueFrom(this.http.get<CaseSummary[]>(`${this.base}/cases`, { params }));
    } catch {
      return this.offline.listCases(category, difficulty);
    }
  }

  getBriefing(caseId: string): Promise<CaseBriefing> {
    if (this.useOffline(caseId)) return Promise.resolve(this.offline.getBriefing(caseId));
    return firstValueFrom(this.http.get<CaseBriefing>(`${this.base}/cases/${caseId}/briefing`, { params: this.langParam() }));
  }

  generateCase(payload: {
    title?: string;
    category: string;
    difficulty: string;
    language?: string;
    location?: string;
    theme?: string;
    time_period?: string;
    suspect_count?: number;
    story_preferences?: string;
  }): Promise<CaseBriefing> {
    if (this.useOffline()) return Promise.resolve(this.offline.generateCase(payload));
    return firstValueFrom(
      this.http.post<CaseBriefing>(`${this.base}/cases/generate`, { ...payload, language: payload.language || this.i18n.lang() })
    );
  }

  async getDailyChallenge(): Promise<{ challenge_date: string; case: CaseBriefing; completed_by_user: boolean }> {
    if (this.useOffline()) return this.offline.getDailyChallenge();
    try {
      return await firstValueFrom(
        this.http.get<{ challenge_date: string; case: CaseBriefing; completed_by_user: boolean }>(
          `${this.base}/daily-challenge`,
          { params: this.langParam() }
        )
      );
    } catch {
      return this.offline.getDailyChallenge();
    }
  }

  createSession(case_id: string, difficulty?: string, language?: string): Promise<SessionSummary> {
    if (this.useOffline(case_id)) return Promise.resolve(this.offline.createSession(case_id, difficulty, language));
    return firstValueFrom(
      this.http.post<SessionSummary>(`${this.base}/sessions`, {
        case_id,
        difficulty,
        language: language || this.i18n.lang(),
      })
    );
  }

  updateSessionLanguage(sessionId: string, language: string): Promise<SessionSummary> {
    if (this.useOffline(sessionId)) return Promise.resolve(this.offline.updateSessionLanguage(sessionId, language));
    return firstValueFrom(
      this.http.patch<SessionSummary>(`${this.base}/sessions/${sessionId}/language`, { language })
    );
  }

  async listSessions(): Promise<SessionSummary[]> {
    const localSessions = this.offline.listSessions();
    if (this.useOffline() || this.auth.isOfflineGuest()) return localSessions;
    try {
      const remote = await firstValueFrom(this.http.get<SessionSummary[]>(`${this.base}/sessions`, { params: this.langParam() }));
      return [...remote, ...localSessions];
    } catch {
      return localSessions;
    }
  }

  getSession(sessionId: string): Promise<SessionSummary> {
    if (this.useOffline(sessionId)) return Promise.resolve(this.offline.getSession(sessionId));
    return firstValueFrom(this.http.get<SessionSummary>(`${this.base}/sessions/${sessionId}`, { params: this.langParam() }));
  }

  getSuspects(sessionId: string): Promise<SuspectPublic[]> {
    if (this.useOffline(sessionId)) return Promise.resolve(this.offline.getSuspects(sessionId));
    return firstValueFrom(this.http.get<SuspectPublic[]>(`${this.base}/sessions/${sessionId}/suspects`, { params: this.langParam() }));
  }

  getConversation(sessionId: string, suspectId: string): Promise<ConversationMessage[]> {
    if (this.useOffline(sessionId)) return Promise.resolve(this.offline.getConversation(sessionId, suspectId));
    return firstValueFrom(
      this.http.get<ConversationMessage[]>(`${this.base}/sessions/${sessionId}/conversations/${suspectId}`, {
        params: this.langParam(),
      })
    );
  }

  interrogate(sessionId: string, suspect_id: string, question: string): Promise<InterrogationResponse> {
    if (this.useOffline(sessionId)) return Promise.resolve(this.offline.interrogate(sessionId, suspect_id, question));
    return firstValueFrom(
      this.http.post<InterrogationResponse>(`${this.base}/sessions/${sessionId}/interrogations`, {
        suspect_id,
        question,
      }, { params: this.langParam() })
    );
  }

  async interrogateStream(
    sessionId: string,
    suspect_id: string,
    question: string,
    onToken: (text: string) => void,
    signal?: AbortSignal
  ): Promise<InterrogationResponse> {
    if (this.useOffline(sessionId)) {
      const res = this.offline.interrogate(sessionId, suspect_id, question);
      onToken(res.suspect_message.message);
      return res;
    }

    const token = this.auth.token();
    const lang = this.i18n.lang();
    const resp = await fetch(`${this.base}/sessions/${sessionId}/interrogations/stream?lang=${lang}`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Accept-Language': lang,
        ...(token ? { Authorization: `Bearer ${token}` } : {}),
      },
      body: JSON.stringify({ suspect_id, question }),
      signal,
    });
    if (!resp.ok || !resp.body) {
      const errBody = await resp.json().catch(() => ({ detail: 'Interrogation link interrupted.' }));
      throw new Error(errBody.detail || 'Interrogation failed.');
    }

    const reader = resp.body.getReader();
    const decoder = new TextDecoder();
    let buffer = '';
    let finalPayload: InterrogationResponse | null = null;

    while (true) {
      const { value, done } = await reader.read();
      if (done) break;
      buffer += decoder.decode(value, { stream: true });
      const lines = buffer.split('\n\n');
      buffer = lines.pop() ?? '';
      for (const block of lines) {
        const line = block.trim();
        if (!line.startsWith('data: ')) continue;
        const evt = JSON.parse(line.slice(6));
        if (evt.type === 'token') onToken(evt.text);
        if (evt.type === 'done') finalPayload = evt.payload as InterrogationResponse;
      }
    }

    if (!finalPayload) throw new Error('Stream ended unexpectedly.');
    return finalPayload;
  }

  presentEvidence(sessionId: string, suspect_id: string, evidence_id: string, question?: string): Promise<InterrogationResponse> {
    if (this.useOffline(sessionId)) {
      return Promise.resolve(this.offline.interrogate(sessionId, suspect_id, question || 'Look at this evidence.', evidence_id));
    }
    return firstValueFrom(
      this.http.post<InterrogationResponse>(`${this.base}/sessions/${sessionId}/present-evidence`, {
        suspect_id,
        evidence_id,
        question,
      }, { params: this.langParam() })
    );
  }

  getScenes(sessionId: string): Promise<CrimeScene[]> {
    if (this.useOffline(sessionId)) return Promise.resolve(this.offline.getScenes(sessionId));
    return firstValueFrom(this.http.get<CrimeScene[]>(`${this.base}/sessions/${sessionId}/scenes`, { params: this.langParam() }));
  }

  getEvidence(sessionId: string): Promise<EvidencePublic[]> {
    if (this.useOffline(sessionId)) return Promise.resolve(this.offline.getEvidence(sessionId));
    return firstValueFrom(this.http.get<EvidencePublic[]>(`${this.base}/sessions/${sessionId}/evidence`, { params: this.langParam() }));
  }

  discoverEvidence(sessionId: string, evidence_id: string, scene_id?: string, hotspot_id?: string): Promise<EvidencePublic> {
    if (this.useOffline(sessionId)) return Promise.resolve(this.offline.discoverEvidence(sessionId, evidence_id));
    return firstValueFrom(
      this.http.post<EvidencePublic>(`${this.base}/sessions/${sessionId}/evidence/discover`, {
        evidence_id,
        scene_id,
        hotspot_id,
      }, { params: this.langParam() })
    );
  }

  updateEvidenceNote(sessionId: string, evidenceId: string, player_note: string): Promise<EvidencePublic> {
    if (this.useOffline(sessionId)) return Promise.resolve(this.offline.updateEvidenceNote(sessionId, evidenceId, player_note));
    return firstValueFrom(
      this.http.patch<EvidencePublic>(`${this.base}/sessions/${sessionId}/evidence/${evidenceId}/note`, {
        player_note,
      }, { params: this.langParam() })
    );
  }

  getBoard(sessionId: string): Promise<EvidenceBoardData> {
    if (this.useOffline(sessionId)) return Promise.resolve(this.offline.getBoard(sessionId));
    return firstValueFrom(this.http.get<EvidenceBoardData>(`${this.base}/sessions/${sessionId}/board`, { params: this.langParam() }));
  }

  saveBoard(sessionId: string, data: EvidenceBoardData): Promise<EvidenceBoardData> {
    if (this.useOffline(sessionId)) return Promise.resolve(this.offline.saveBoard(sessionId, data));
    return firstValueFrom(this.http.put<EvidenceBoardData>(`${this.base}/sessions/${sessionId}/board`, data));
  }

  getNotes(sessionId: string): Promise<{ notes: NoteItem[] }> {
    if (this.useOffline(sessionId)) return Promise.resolve(this.offline.getNotes(sessionId));
    return firstValueFrom(this.http.get<{ notes: NoteItem[] }>(`${this.base}/sessions/${sessionId}/notes`));
  }

  saveNotes(sessionId: string, notes: NoteItem[]): Promise<{ notes: NoteItem[] }> {
    if (this.useOffline(sessionId)) return Promise.resolve(this.offline.saveNotes(sessionId, notes));
    return firstValueFrom(this.http.put<{ notes: NoteItem[] }>(`${this.base}/sessions/${sessionId}/notes`, { notes }));
  }

  getTimeline(sessionId: string): Promise<{ events: TimelineEvent[] }> {
    if (this.useOffline(sessionId)) return Promise.resolve(this.offline.getTimeline(sessionId));
    return firstValueFrom(this.http.get<{ events: TimelineEvent[] }>(`${this.base}/sessions/${sessionId}/timeline`));
  }

  saveTimeline(sessionId: string, events: TimelineEvent[]): Promise<{ events: TimelineEvent[] }> {
    if (this.useOffline(sessionId)) return Promise.resolve(this.offline.saveTimeline(sessionId, events));
    return firstValueFrom(
      this.http.put<{ events: TimelineEvent[] }>(`${this.base}/sessions/${sessionId}/timeline`, { events })
    );
  }

  analyzeContradictions(sessionId: string): Promise<ContradictionItem[]> {
    if (this.useOffline(sessionId)) return Promise.resolve(this.offline.analyzeContradictions(sessionId));
    return firstValueFrom(
      this.http.post<ContradictionItem[]>(`${this.base}/sessions/${sessionId}/contradictions/analyze`, {}, { params: this.langParam() })
    );
  }

  requestHint(sessionId: string, requested_level?: number): Promise<HintResponse> {
    if (this.useOffline(sessionId)) return Promise.resolve(this.offline.requestHint(sessionId, requested_level));
    return firstValueFrom(
      this.http.post<HintResponse>(`${this.base}/sessions/${sessionId}/hints`, { requested_level }, { params: this.langParam() })
    );
  }

  submitAccusation(
    sessionId: string,
    payload: {
      accused_suspect_id: string;
      motive: string;
      evidence_ids: string[];
      reasoning: string;
      reconstructed_summary: string;
      confidence: number;
    }
  ): Promise<ResultsData> {
    if (this.useOffline(sessionId)) return Promise.resolve(this.offline.submitAccusation(sessionId, payload));
    return firstValueFrom(
      this.http.post<ResultsData>(`${this.base}/sessions/${sessionId}/accusation`, payload, { params: this.langParam() })
    );
  }

  getResults(sessionId: string): Promise<ResultsData> {
    if (this.useOffline(sessionId)) return Promise.resolve(this.offline.getResults(sessionId));
    return firstValueFrom(this.http.get<ResultsData>(`${this.base}/sessions/${sessionId}/results`, { params: this.langParam() }));
  }

  abandonSession(sessionId: string): Promise<SessionSummary> {
    if (this.useOffline(sessionId)) return Promise.resolve(this.offline.abandonSession(sessionId));
    return firstValueFrom(this.http.post<SessionSummary>(`${this.base}/sessions/${sessionId}/abandon`, {}));
  }

  async getLeaderboard(scope: 'global' | 'weekly' | 'daily' = 'global'): Promise<LeaderboardEntry[]> {
    if (this.useOffline()) return this.offline.getLeaderboard();
    try {
      return await firstValueFrom(this.http.get<LeaderboardEntry[]>(`${this.base}/leaderboards/${scope}`, { params: this.langParam() }));
    } catch {
      return this.offline.getLeaderboard();
    }
  }

  getAdminOverview(): Promise<Record<string, unknown>> {
    return firstValueFrom(this.http.get<Record<string, unknown>>(`${this.base}/admin/overview`));
  }
}
