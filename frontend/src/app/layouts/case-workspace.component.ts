import { Component, OnInit, effect, inject, signal } from '@angular/core';
import { CommonModule } from '@angular/common';
import { ActivatedRoute, RouterLink, RouterLinkActive, RouterOutlet } from '@angular/router';
import { ApiService } from '../core/services/api.service';
import { AudioService } from '../core/services/audio.service';
import { ToastService } from '../core/services/toast.service';
import { I18nService } from '../core/services/i18n.service';
import { HintResponse, SessionSummary } from '../core/models/game.models';

@Component({
  selector: 'mc-case-workspace',
  standalone: true,
  imports: [CommonModule, RouterOutlet, RouterLink, RouterLinkActive],
  template: `
    <div class="min-h-screen flex flex-col bg-[#080B12]">
      <!-- Top Investigation HUD -->
      <header class="sticky top-0 z-40 noir-glass border-b border-[#293241]">
        <div class="max-w-[1600px] mx-auto px-3 sm:px-5 h-14 flex items-center justify-between gap-3">
          <div class="flex items-center gap-3 min-w-0">
            <a routerLink="/dashboard" class="btn-ghost !px-2.5 !py-1 text-xs shrink-0 whitespace-nowrap">{{ i18n.t('hqBack') }}</a>
            @if (session(); as s) {
              <div class="min-w-0">
                <div class="flex items-center gap-2">
                  <span class="font-meta text-[10px] text-[#D4AF37] uppercase tracking-wider hidden sm:inline">{{ s.case_number }}</span>
                  <h1 class="font-display text-xs sm:text-sm font-bold text-[#F8FAFC] truncate">{{ s.case_title }}</h1>
                  @if (s.is_mock_mode) {
                    <span class="text-[9px] font-meta uppercase px-1.5 py-0.5 rounded bg-[#38BDF8]/15 text-[#38BDF8] border border-[#38BDF8]/30 shrink-0">
                      {{ i18n.t('demoAi') }}
                    </span>
                  }
                </div>
                <div class="flex items-center gap-3 text-[11px] font-meta text-[#94A3B8]">
                  <span>{{ i18n.t('evidence') }}: <strong class="text-[#F8FAFC]">{{ s.discovered_evidence_count }}/{{ s.total_evidence_count }}</strong></span>
                  <span class="hidden sm:inline">{{ i18n.t('suspectsCol') }}: <strong class="text-[#F8FAFC]">{{ s.interrogated_suspects_count }}/{{ s.total_suspects_count }}</strong></span>
                  <span class="uppercase text-[#D4AF37]">{{ i18n.difficultyLabel(s.difficulty) }}</span>
                </div>
              </div>
            }
          </div>

          <div class="flex items-center gap-2 shrink-0">
            <a routerLink="/settings" class="btn-ghost !px-2.5 !py-1.5 text-xs" [title]="i18n.t('settings')">🌐 {{ i18n.lang().toUpperCase() }}</a>
            <button
              type="button"
              class="btn-ghost !px-2.5 !py-1.5 text-xs"
              (click)="audio.toggleRain()"
              [title]="i18n.t('rainAmbience')"
            >{{ audio.rainActive() ? '🌧' : '🔇' }}</button>

            @if (session() && session()!.status === 'active') {
              <button
                type="button"
                class="btn-gold !px-3 !py-1.5 text-xs whitespace-nowrap"
                (click)="askHint()"
                [disabled]="hintLoading()"
              >
                💡 {{ i18n.t('hint') }}
                @if (session()!.max_hints >= 0) {
                  <span class="opacity-80">({{ Math.max(0, session()!.max_hints - session()!.hints_used) }})</span>
                }
              </button>
              <a [routerLink]="['/play', sessionId(), 'accuse']" class="btn-crimson !px-3 !py-1.5 text-xs whitespace-nowrap">
                ⚖️ {{ i18n.t('accuse') }}
              </a>
            } @else if (session()?.status === 'completed') {
              <a [routerLink]="['/play', sessionId(), 'results']" class="btn-gold !px-3 !py-1.5 text-xs whitespace-nowrap">
                {{ i18n.t('reviewVerdict') }}
              </a>
            }
          </div>
        </div>

        <!-- Workspace Module Navigation Tabs -->
        <nav class="border-t border-[#293241]/80 bg-[#0C1018]/90 overflow-x-auto">
          <div class="max-w-[1600px] mx-auto px-3 sm:px-5 flex items-center gap-1 min-w-max">
            <a [routerLink]="['/play', sessionId(), 'scene']" routerLinkActive="border-b-2 border-[#DC2626] text-[#F8FAFC]" class="px-3 py-2.5 text-xs font-medium text-[#94A3B8] hover:text-white transition-colors">🔍 {{ i18n.t('crimeScene') }}</a>
            <a [routerLink]="['/play', sessionId(), 'interrogation']" routerLinkActive="border-b-2 border-[#DC2626] text-[#F8FAFC]" class="px-3 py-2.5 text-xs font-medium text-[#94A3B8] hover:text-white transition-colors">🎙️ {{ i18n.t('interrogation') }}</a>
            <a [routerLink]="['/play', sessionId(), 'evidence']" routerLinkActive="border-b-2 border-[#DC2626] text-[#F8FAFC]" class="px-3 py-2.5 text-xs font-medium text-[#94A3B8] hover:text-white transition-colors">🗂️ {{ i18n.t('evidence') }}</a>
            <a [routerLink]="['/play', sessionId(), 'board']" routerLinkActive="border-b-2 border-[#DC2626] text-[#F8FAFC]" class="px-3 py-2.5 text-xs font-medium text-[#94A3B8] hover:text-white transition-colors">🕸️ {{ i18n.t('board') }}</a>
            <a [routerLink]="['/play', sessionId(), 'timeline']" routerLinkActive="border-b-2 border-[#DC2626] text-[#F8FAFC]" class="px-3 py-2.5 text-xs font-medium text-[#94A3B8] hover:text-white transition-colors">🕒 {{ i18n.t('timeline') }}</a>
            <a [routerLink]="['/play', sessionId(), 'notebook']" routerLinkActive="border-b-2 border-[#DC2626] text-[#F8FAFC]" class="px-3 py-2.5 text-xs font-medium text-[#94A3B8] hover:text-white transition-colors">📓 {{ i18n.t('notebook') }}</a>
            @if (session()?.status === 'completed') {
              <a [routerLink]="['/play', sessionId(), 'results']" routerLinkActive="border-b-2 border-[#D4AF37] text-[#D4AF37]" class="px-3 py-2.5 text-xs font-medium text-[#D4AF37]">🏁 {{ i18n.t('verdict') }}</a>
            }
          </div>
        </nav>
      </header>

      <!-- Hint Drawer Modal -->
      @if (activeHint(); as h) {
        <div class="max-w-3xl mx-auto w-full px-4 pt-4">
          <div class="noir-card rounded-lg p-4 border-l-4 border-l-[#D4AF37] flex items-start justify-between gap-4">
            <div>
              <p class="font-meta text-[11px] uppercase tracking-widest text-[#D4AF37] mb-1">{{ i18n.t('hintDispatch') }} {{ h.hint_level }}</p>
              <p class="text-sm text-[#F8FAFC] leading-relaxed">{{ h.hint_text }}</p>
            </div>
            <button type="button" class="text-[#94A3B8] hover:text-white text-sm" (click)="activeHint.set(null)">✕</button>
          </div>
        </div>
      }

      <main class="flex-1 w-full max-w-[1600px] mx-auto px-3 sm:px-5 py-4 sm:py-6">
        <router-outlet></router-outlet>
      </main>
    </div>
  `,
})
export class CaseWorkspaceComponent implements OnInit {
  private readonly route = inject(ActivatedRoute);
  private readonly api = inject(ApiService);
  private readonly toast = inject(ToastService);
  readonly audio = inject(AudioService);
  readonly i18n = inject(I18nService);
  readonly Math = Math;

  readonly sessionId = signal('');
  readonly session = signal<SessionSummary | null>(null);
  readonly activeHint = signal<HintResponse | null>(null);
  readonly hintLoading = signal(false);
  private sessionSeq = 0;

  constructor() {
    effect(() => {
      const _lang = this.i18n.lang();
      const id = this.sessionId();
      if (id && _lang) {
        this.refreshSession();
      }
    });
  }

  async ngOnInit(): Promise<void> {
    this.route.paramMap.subscribe(async (params) => {
      const id = params.get('sessionId') || '';
      this.sessionId.set(id);
      if (id) {
        await this.refreshSession();
      }
    });
  }

  async refreshSession(): Promise<void> {
    const seq = ++this.sessionSeq;
    const lang = this.i18n.lang();
    try {
      const s = await this.api.getSession(this.sessionId());
      if (seq === this.sessionSeq && lang === this.i18n.lang()) {
        this.session.set(s);
      }
    } catch {
      this.toast.error('Connection to headquarters interrupted.');
    }
  }

  async askHint(): Promise<void> {
    this.hintLoading.set(true);
    try {
      const h = await this.api.requestHint(this.sessionId());
      this.activeHint.set(h);
      await this.refreshSession();
      this.audio.playTone(440, 0.14);
    } catch (err: unknown) {
      const msg = (err as { error?: { detail?: string } })?.error?.detail || 'No hints available.';
      this.toast.warning(msg);
    } finally {
      this.hintLoading.set(false);
    }
  }
}
