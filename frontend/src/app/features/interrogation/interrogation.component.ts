import { Component, OnInit, effect, inject, signal } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { ActivatedRoute } from '@angular/router';
import { ApiService } from '../../core/services/api.service';
import { AudioService } from '../../core/services/audio.service';
import { ToastService } from '../../core/services/toast.service';
import { I18nService } from '../../core/services/i18n.service';
import { CaseWorkspaceComponent } from '../../layouts/case-workspace.component';
import { ContradictionItem, ConversationMessage, EvidencePublic, SuspectPublic } from '../../core/models/game.models';

@Component({
  selector: 'mc-interrogation',
  standalone: true,
  imports: [CommonModule, FormsModule],
  template: `
    <div class="grid lg:grid-cols-12 gap-4">
      <!-- Left Panel: Suspect & Witness Roster -->
      <aside class="lg:col-span-3 noir-card rounded-xl p-4 space-y-2.5 max-h-[75vh] overflow-y-auto">
        <h2 class="font-meta text-[11px] uppercase tracking-widest text-[#D4AF37] mb-2">{{ i18n.t('personsOfInterest') }}</h2>
        @for (s of suspects(); track s.id) {
          <button
            type="button"
            class="w-full text-left p-3 rounded-lg border transition-all"
            [ngClass]="selectedSuspect()?.id === s.id
              ? 'bg-[#DC2626]/15 border-[#DC2626] text-[#F8FAFC]'
              : 'bg-[#0C1018] border-[#293241] hover:border-[#D4AF37]/50 text-[#CBD5E1]'"
            (click)="selectSuspect(s)"
          >
            <div class="flex items-center justify-between gap-2">
              <div class="flex items-center gap-2.5 min-w-0">
                <div class="w-11 h-11 rounded-full overflow-hidden bg-[#171D29] border-2 shrink-0 transition-all"
                  [ngClass]="selectedSuspect()?.id === s.id ? 'border-[#DC2626] shadow-[0_0_12px_rgba(220,38,38,0.45)]' : 'border-[#D4AF37]/40'">
                  <img
                    [src]="avatarSrc(s)"
                    [alt]="s.name"
                    class="w-full h-full object-cover portrait-alive"
                    loading="lazy"
                    (error)="onAvatarError($event)"
                  />
                </div>
                <div class="min-w-0">
                  <p class="font-semibold text-sm truncate">{{ s.name }}</p>
                  <p class="text-[10px] text-[#D4AF37] truncate">{{ s.occupation }}</p>
                  <p class="text-[10px] text-[#94A3B8] truncate">{{ s.relationship_to_victim }}</p>
                </div>
              </div>
              <span class="font-meta text-[9px] uppercase px-1.5 py-0.5 rounded bg-[#171D29] text-[#38BDF8] shrink-0">
                {{ i18n.roleLabel(s.role_type) }}
              </span>
            </div>
            <div class="mt-2 flex items-center justify-between text-[10px] font-meta text-[#94A3B8]">
              <span>{{ i18n.emotionLabel(s.emotion) }}</span>
              <span>{{ i18n.t('askedLabel') }}: {{ s.interrogation_count }}</span>
            </div>
          </button>
        }
      </aside>

      <!-- Center Panel: Interrogation Room Dialogue -->
      <section class="lg:col-span-6 noir-card rounded-xl flex flex-col h-[75vh] overflow-hidden">
        @if (selectedSuspect(); as sus) {
          <div class="p-4 border-b border-[#293241] bg-[#0C1018] flex items-center justify-between gap-3">
            <div class="flex items-center gap-3.5">
              <div
                class="w-16 h-16 rounded-xl overflow-hidden bg-gradient-to-br from-[#293241] to-[#10151F] border-2 border-[#D4AF37]/60 shrink-0 transition-all"
                [ngClass]="streamingText() ? 'portrait-speaking' : ''"
              >
                <img
                  [src]="avatarSrc(sus)"
                  [alt]="sus.name"
                  class="w-full h-full object-cover portrait-alive"
                  (error)="onAvatarError($event)"
                />
              </div>
              <div>
                <h2 class="font-display text-lg font-bold leading-tight">{{ sus.name }}</h2>
                <p class="text-xs text-[#D4AF37]">{{ sus.occupation }} • {{ sus.relationship_to_victim }}</p>
                <p class="text-[11px] text-[#94A3B8]">{{ i18n.emotionLabel(sus.emotion) }}</p>
              </div>
            </div>
            <button
              type="button"
              class="btn-ghost !px-2.5 !py-1 text-xs"
              (click)="ttsEnabled.set(!ttsEnabled())"
              [title]="i18n.t('ttsLabel')"
            >
              {{ ttsEnabled() ? '🔊 ' + i18n.t('ttsLabel') : '🔇 ' + i18n.t('ttsLabel') }}
            </button>
          </div>

          @if (latestContradiction(); as ctr) {
            <div class="mx-4 mt-3 p-3 rounded-lg bg-[#22C55E]/15 border border-[#22C55E]/60 flex items-start justify-between gap-3">
              <div>
                <p class="font-meta text-[10px] uppercase tracking-wider text-[#22C55E]">⚡ {{ i18n.t('contradictionDetected') }}</p>
                <p class="text-xs text-[#F8FAFC] font-semibold mt-0.5">{{ ctr.title }}</p>
                <p class="text-[11px] text-[#CBD5E1]">{{ ctr.explanation }}</p>
              </div>
              <button type="button" class="text-xs text-[#94A3B8]" (click)="latestContradiction.set(null)">✕</button>
            </div>
          }

          <div class="flex-1 overflow-y-auto p-4 space-y-3">
            @if (messages().length === 0 && !streamingText()) {
              <div class="h-full flex flex-col items-center justify-center text-center px-6">
                <p class="font-display text-base text-[#D4AF37] mb-1">{{ i18n.t('interrogationReady') }}</p>
                <p class="text-xs text-[#94A3B8] max-w-sm">{{ i18n.t('interrogationEmptyDesc') }}</p>
                <div class="flex flex-wrap justify-center gap-2 mt-4">
                  <button type="button" class="btn-ghost text-xs" (click)="askQuick(i18n.t('quickAlibi'))">{{ i18n.t('quickAlibi') }}</button>
                  <button type="button" class="btn-ghost text-xs" (click)="askQuick(i18n.t('quickHeard'))">{{ i18n.t('quickHeard') }}</button>
                  <button type="button" class="btn-ghost text-xs" (click)="askQuick(i18n.t('quickConflict'))">{{ i18n.t('quickConflict') }}</button>
                </div>
              </div>
            }

            @for (m of messages(); track m.id) {
              <div class="flex" [ngClass]="m.sender === 'player' ? 'justify-end' : 'justify-start'">
                <div
                  class="max-w-[85%] rounded-lg px-4 py-2.5 text-sm leading-relaxed"
                  [ngClass]="m.sender === 'player'
                    ? 'bg-[#1F2937] border border-[#38BDF8]/30 text-[#F8FAFC]'
                    : 'bg-[#161116] border border-[#DC2626]/35 text-[#F8FAFC]'"
                >
                  <div class="flex items-center justify-between gap-3 mb-1">
                    <span class="font-meta text-[10px] uppercase tracking-wider"
                      [ngClass]="m.sender === 'player' ? 'text-[#38BDF8]' : 'text-[#FCA5A5]'">
                      {{ m.sender === 'player' ? i18n.t('diff_detective') : sus.name }}
                    </span>
                    @if (m.sender === 'suspect') {
                      <span class="font-meta text-[9px] text-[#94A3B8] uppercase">{{ i18n.emotionLabel(m.emotion) }}</span>
                    }
                  </div>
                  @if (m.presented_evidence_id) {
                    <span class="inline-block mb-1 font-meta text-[10px] px-1.5 py-0.5 rounded bg-[#D4AF37]/15 text-[#F6E08A] border border-[#D4AF37]/30">
                      📎 {{ i18n.t('evidencePresented') }}
                    </span>
                  }
                  <p>{{ m.message }}</p>
                </div>
              </div>
            }

            @if (streamingText()) {
              <div class="flex justify-start">
                <div class="max-w-[85%] rounded-lg px-4 py-2.5 text-sm bg-[#161116] border border-[#DC2626]/35 text-[#F8FAFC]">
                  <span class="font-meta text-[10px] uppercase text-[#FCA5A5] block mb-1">{{ sus.name }} • {{ i18n.t('typingLabel') }}</span>
                  <p>{{ streamingText() }}<span class="inline-block w-1.5 h-3.5 bg-[#D4AF37] ml-0.5 animate-pulse"></span></p>
                </div>
              </div>
            }
          </div>

          <form (ngSubmit)="send()" class="p-3 border-t border-[#293241] bg-[#0C1018] flex items-center gap-2">
            <button
              type="button"
              class="btn-ghost !px-3 !py-2.5 text-xs shrink-0"
              [ngClass]="listening() ? '!border-[#DC2626] !text-[#FCA5A5]' : ''"
              (click)="toggleVoice()"
              title="Voice"
              aria-label="Toggle voice input"
            >
              {{ listening() ? '⏹' : '🎤' }}
            </button>
            <input
              type="text"
              [(ngModel)]="questionText"
              name="question"
              class="noir-input flex-1"
              [placeholder]="i18n.t('questionPlaceholder')"
              [disabled]="sending()"
            />
            @if (sending()) {
              <button type="button" class="btn-ghost !py-2.5 text-xs" (click)="cancelStream()">{{ i18n.t('stop') }}</button>
            } @else {
              <button type="submit" class="btn-crimson !py-2.5 !px-4 text-xs shrink-0" [disabled]="!questionText.trim()">
                {{ i18n.t('ask') }}
              </button>
            }
          </form>
        }
      </section>

      <!-- Right Panel: Character Dossier & Present Evidence -->
      <aside class="lg:col-span-3 noir-card rounded-xl p-4 space-y-4 max-h-[75vh] overflow-y-auto">
        @if (selectedSuspect(); as sus) {
          <div>
            <h3 class="font-meta text-[10px] uppercase tracking-widest text-[#D4AF37] mb-2">{{ i18n.t('psychState') }}</h3>
            <div class="space-y-2 text-xs">
              <div>
                <div class="flex justify-between font-meta text-[10px] text-[#94A3B8] mb-1">
                  <span>{{ i18n.t('trustLabel') }}</span><span>{{ sus.trust_level }}%</span>
                </div>
                <div class="h-1.5 rounded-full bg-[#0C1018] overflow-hidden">
                  <div class="h-full bg-[#22C55E] transition-all" [style.width.%]="sus.trust_level"></div>
                </div>
              </div>
              <div>
                <div class="flex justify-between font-meta text-[10px] text-[#94A3B8] mb-1">
                  <span>{{ i18n.t('stressLabel') }}</span><span>{{ sus.stress_level }}%</span>
                </div>
                <div class="h-1.5 rounded-full bg-[#0C1018] overflow-hidden">
                  <div class="h-full bg-[#DC2626] transition-all" [style.width.%]="sus.stress_level"></div>
                </div>
              </div>
            </div>
            <p class="text-[11px] text-[#94A3B8] mt-2 leading-relaxed">
              <strong class="text-[#F8FAFC]">{{ i18n.t('statedAlibi') }}:</strong> {{ sus.alibi_public }}
            </p>
          </div>

          <div class="border-t border-[#293241] pt-3">
            <h3 class="font-meta text-[10px] uppercase tracking-widest text-[#D4AF37] mb-2">
              {{ i18n.t('presentEvidenceTitle') }} ({{ discoveredEvidence().length }})
            </h3>
            <div class="space-y-2">
              @for (ev of discoveredEvidence(); track ev.id) {
                <button
                  type="button"
                  class="w-full text-left p-2.5 rounded-md bg-[#0C1018] border border-[#293241] hover:border-[#D4AF37] transition-colors text-xs"
                  (click)="present(ev)"
                  [disabled]="sending()"
                >
                  <span class="font-semibold text-[#F8FAFC] block">{{ ev.title }}</span>
                  <span class="text-[10px] font-meta text-[#94A3B8] uppercase">{{ i18n.t('presentTo') }} {{ sus.name }} →</span>
                </button>
              }
            </div>
          </div>
        }
      </aside>
    </div>
  `,
})
export class InterrogationComponent implements OnInit {
  private readonly route = inject(ActivatedRoute);
  private readonly api = inject(ApiService);
  private readonly audio = inject(AudioService);
  private readonly toast = inject(ToastService);
  readonly i18n = inject(I18nService);
  private readonly workspace = inject(CaseWorkspaceComponent, { optional: true });

  readonly sessionId = signal('');
  readonly suspects = signal<SuspectPublic[]>([]);
  readonly selectedSuspect = signal<SuspectPublic | null>(null);
  readonly messages = signal<ConversationMessage[]>([]);
  readonly discoveredEvidence = signal<EvidencePublic[]>([]);
  readonly latestContradiction = signal<ContradictionItem | null>(null);
  readonly streamingText = signal('');
  readonly sending = signal(false);
  readonly listening = signal(false);
  readonly ttsEnabled = signal(false);
  questionText = '';

  private abortCtrl?: AbortController;
  private dataSeq = 0;
  private convSeq = 0;

  constructor() {
    effect(() => {
      const _lang = this.i18n.lang();
      if (this.sessionId() && _lang) {
        this.loadData(this.selectedSuspect()?.id);
      }
    });
  }

  async ngOnInit(): Promise<void> {
    const sid = this.route.parent?.snapshot.paramMap.get('sessionId') || '';
    this.sessionId.set(sid);
    if (!sid) return;
    await this.loadData();
  }

  private async loadData(keepSuspectId?: string): Promise<void> {
    const seq = ++this.dataSeq;
    const lang = this.i18n.lang();
    const sid = this.sessionId();
    const [susList, evList] = await Promise.all([this.api.getSuspects(sid), this.api.getEvidence(sid)]);
    if (seq !== this.dataSeq || lang !== this.i18n.lang()) return;
    this.suspects.set(susList);
    this.discoveredEvidence.set(evList.filter((e) => e.discovered));
    const target = susList.find((s) => s.id === keepSuspectId) || susList[0];
    if (target) {
      await this.selectSuspect(target);
    }
  }

  initials(name: string): string {
    return name.split(' ').map((p) => p[0]).join('').slice(0, 2).toUpperCase();
  }

  avatarSrc(sus: SuspectPublic): string {
    if (sus.avatar_url && sus.avatar_url.startsWith('assets/')) return sus.avatar_url;
    return 'assets/characters/michael-carter.jpg';
  }

  onAvatarError(event: Event): void {
    const img = event.target as HTMLImageElement;
    if (!img.dataset['fallbackApplied']) {
      img.dataset['fallbackApplied'] = '1';
      img.src = 'assets/characters/arthur-grant.svg';
    }
  }

  async selectSuspect(sus: SuspectPublic): Promise<void> {
    this.selectedSuspect.set(sus);
    this.latestContradiction.set(null);
    const seq = ++this.convSeq;
    const lang = this.i18n.lang();
    const hist = await this.api.getConversation(this.sessionId(), sus.id);
    if (seq === this.convSeq && lang === this.i18n.lang() && this.selectedSuspect()?.id === sus.id) {
      this.messages.set(hist);
    }
  }

  askQuick(q: string): void {
    this.questionText = q;
    this.send();
  }

  async send(): Promise<void> {
    const sus = this.selectedSuspect();
    const q = this.questionText.trim();
    if (!sus || !q || this.sending()) return;

    this.questionText = '';
    this.sending.set(true);
    this.streamingText.set('');
    this.abortCtrl = new AbortController();

    try {
      const resp = await this.api.interrogateStream(
        this.sessionId(),
        sus.id,
        q,
        (chunk) => this.streamingText.update((prev) => prev + chunk),
        this.abortCtrl.signal
      );
      this.streamingText.set('');
      this.messages.update((list) => [...list, resp.player_message, resp.suspect_message]);
      this.applyStateUpdate(sus.id, resp.character_state);
      this.speakIfEnabled(resp.suspect_message.message);
      await this.workspace?.refreshSession();
    } catch (err: unknown) {
      this.streamingText.set('');
      if ((err as { name?: string })?.name !== 'AbortError') {
        this.toast.error((err as Error).message || 'Interrogation link interrupted.');
      }
    } finally {
      this.sending.set(false);
    }
  }

  cancelStream(): void {
    this.abortCtrl?.abort();
    this.streamingText.set('');
    this.sending.set(false);
  }

  async present(ev: EvidencePublic): Promise<void> {
    const sus = this.selectedSuspect();
    if (!sus || this.sending()) return;
    this.sending.set(true);
    try {
      const resp = await this.api.presentEvidence(this.sessionId(), sus.id, ev.id);
      this.messages.update((list) => [...list, resp.player_message, resp.suspect_message]);
      this.applyStateUpdate(sus.id, resp.character_state);
      if (resp.detected_contradiction) {
        this.latestContradiction.set(resp.detected_contradiction);
        this.audio.playDiscovery();
        this.toast.success(resp.detected_contradiction.title);
      }
      this.speakIfEnabled(resp.suspect_message.message);
      await this.workspace?.refreshSession();
    } catch (err: unknown) {
      const msg = (err as { error?: { detail?: string } })?.error?.detail || 'Could not present evidence.';
      this.toast.warning(msg);
    } finally {
      this.sending.set(false);
    }
  }

  private applyStateUpdate(
    suspectId: string,
    cs: { trust_level: number; stress_level: number; emotion: string; expression: string; interrogation_count: number }
  ): void {
    this.suspects.update((list) => list.map((s) => (s.id === suspectId ? { ...s, ...cs } : s)));
    const cur = this.selectedSuspect();
    if (cur?.id === suspectId) {
      this.selectedSuspect.set({ ...cur, ...cs });
    }
  }

  private speakIfEnabled(text: string): void {
    if (!this.ttsEnabled() || typeof window === 'undefined' || !('speechSynthesis' in window)) return;
    window.speechSynthesis.cancel();
    const utter = new SpeechSynthesisUtterance(text);
    utter.lang = this.i18n.lang() === 'hi' ? 'hi-IN' : this.i18n.lang() === 'kn' ? 'kn-IN' : 'en-US';
    utter.rate = 0.96;
    window.speechSynthesis.speak(utter);
  }

  toggleVoice(): void {
    const SR =
      (window as unknown as { SpeechRecognition?: new () => unknown; webkitSpeechRecognition?: new () => unknown })
        .SpeechRecognition ||
      (window as unknown as { webkitSpeechRecognition?: new () => unknown }).webkitSpeechRecognition;
    if (!SR) {
      this.toast.info('Voice input is not supported in this browser — please type your question.');
      return;
    }
    const rec = new SR() as {
      lang: string;
      interimResults: boolean;
      onresult: (e: { results: ArrayLike<ArrayLike<{ transcript: string }>> }) => void;
      onend: () => void;
      onerror: () => void;
      start: () => void;
    };
    rec.lang = this.i18n.lang() === 'hi' ? 'hi-IN' : this.i18n.lang() === 'kn' ? 'kn-IN' : 'en-US';
    rec.interimResults = false;
    this.listening.set(true);
    rec.onresult = (e) => {
      const spoken = e.results?.[0]?.[0]?.transcript || '';
      if (spoken) this.questionText = (this.questionText + ' ' + spoken).trim();
    };
    rec.onend = () => this.listening.set(false);
    rec.onerror = () => {
      this.listening.set(false);
      this.toast.warning('Microphone unavailable. Please use text input.');
    };
    rec.start();
  }
}
