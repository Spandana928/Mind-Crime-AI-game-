import { Component, OnInit, effect, inject, signal } from '@angular/core';
import { CommonModule } from '@angular/common';
import { ActivatedRoute, Router, RouterLink } from '@angular/router';
import { ApiService } from '../../core/services/api.service';
import { AuthService } from '../../core/services/auth.service';
import { I18nService } from '../../core/services/i18n.service';
import { CaseBriefing } from '../../core/models/game.models';

@Component({
  selector: 'mc-case-briefing',
  standalone: true,
  imports: [CommonModule, RouterLink],
  template: `
    @if (briefing(); as b) {
      <div class="max-w-5xl mx-auto space-y-6">
        <div class="flex items-center justify-between">
          <a routerLink="/cases" class="btn-ghost text-xs">{{ i18n.t('backToArchives') }}</a>
          <span class="dossier-stamp text-[10px] px-3 py-1 rounded">{{ b.case_number }}</span>
        </div>

        <article class="noir-card rounded-xl p-6 sm:p-8 border border-[#D4AF37]/30 space-y-6">
          <div class="flex flex-col md:flex-row md:items-start justify-between gap-4 border-b border-[#293241] pb-5">
            <div>
              <span class="font-meta text-[11px] uppercase tracking-widest text-[#DC2626]">
                {{ i18n.categoryLabel(b.category) }} • {{ i18n.difficultyLabel(b.difficulty) }}
              </span>
              <h1 class="font-display text-3xl sm:text-4xl font-bold mt-1">{{ b.title }}</h1>
              <p class="text-xs text-[#94A3B8] mt-1">📍 {{ b.location }} &nbsp;•&nbsp; {{ b.time_period }}</p>
            </div>
            <button type="button" class="btn-crimson shrink-0" (click)="begin()" [disabled]="starting()">
              {{ starting() ? i18n.t('startingSession') : i18n.t('startInvestigation') }}
            </button>
          </div>

          <div class="grid md:grid-cols-3 gap-5">
            <div class="md:col-span-2 space-y-4">
              <div>
                <h2 class="font-meta text-[11px] uppercase tracking-widest text-[#D4AF37] mb-2">{{ i18n.t('backgroundBriefing') }}</h2>
                <p class="text-sm text-[#E2E8F0] leading-relaxed whitespace-pre-line">{{ b.briefing }}</p>
              </div>
              <div>
                <h2 class="font-meta text-[11px] uppercase tracking-widest text-[#D4AF37] mb-2">{{ i18n.t('objectivesTitle') }}</h2>
                <ul class="space-y-1.5 text-sm text-[#CBD5E1]">
                  @for (obj of b.objectives; track obj) {
                    <li class="flex items-start gap-2">
                      <span class="text-[#DC2626] mt-0.5">▸</span>
                      <span>{{ obj }}</span>
                    </li>
                  }
                </ul>
              </div>
            </div>

            <div class="p-4 rounded-lg bg-[#0C1018] border border-[#293241] space-y-2 text-xs">
              <h2 class="font-meta text-[10px] uppercase tracking-widest text-[#FCA5A5]">{{ i18n.t('victimTitle') }}</h2>
              <p class="font-display text-base font-bold text-[#F8FAFC]">{{ b.victim_profile.name }}</p>
              <p class="text-[#94A3B8]">{{ b.victim_profile.occupation }}</p>
              <p class="text-[#CBD5E1] leading-relaxed">{{ b.victim_profile.details }}</p>
              <div class="pt-2 border-t border-[#293241] font-meta text-[11px] text-[#D4AF37]">
                {{ i18n.t('windowLabel') }}: {{ b.victim_profile.time_of_death_window }}
              </div>
            </div>
          </div>

          <div>
            <h2 class="font-meta text-[11px] uppercase tracking-widest text-[#D4AF37] mb-3">{{ i18n.t('personsOfInterest') }} ({{ b.suspects.length }})</h2>
            <div class="grid sm:grid-cols-2 lg:grid-cols-4 gap-3">
              @for (s of b.suspects; track s.id) {
                <div class="p-4 rounded-lg bg-[#0C1018] border border-[#293241] flex flex-col gap-2">
                  <div class="flex items-center gap-3">
                    <img
                      [src]="s.avatar_url.startsWith('assets/') ? s.avatar_url : 'assets/characters/michael-carter.jpg'"
                      [alt]="s.name"
                      class="w-12 h-12 rounded-full object-cover border border-[#D4AF37]/50 portrait-alive shrink-0"
                      loading="lazy"
                    />
                    <div class="min-w-0">
                      <span class="font-semibold text-sm block truncate">{{ s.name }}</span>
                      <span class="font-meta text-[9px] uppercase text-[#38BDF8]">{{ i18n.roleLabel(s.role_type) }}</span>
                    </div>
                  </div>
                  <p class="text-[11px] text-[#D4AF37]">{{ s.relationship_to_victim }} • {{ s.occupation }}</p>
                  <p class="text-xs text-[#94A3B8] leading-snug">{{ s.alibi_public }}</p>
                </div>
              }
            </div>
          </div>
        </article>
      </div>
    } @else {
      <div class="noir-card rounded-xl p-10 text-center text-sm text-[#94A3B8]">{{ i18n.t('loadingBriefing') }}</div>
    }
  `,
})
export class CaseBriefingComponent implements OnInit {
  private readonly route = inject(ActivatedRoute);
  private readonly api = inject(ApiService);
  private readonly auth = inject(AuthService);
  private readonly router = inject(Router);
  readonly i18n = inject(I18nService);

  private caseId = '';
  readonly briefing = signal<CaseBriefing | null>(null);
  readonly starting = signal(false);

  constructor() {
    effect(() => {
      const _lang = this.i18n.lang();
      if (this.caseId && _lang) {
        this.loadBriefing();
      }
    });
  }

  async ngOnInit(): Promise<void> {
    this.caseId = this.route.snapshot.paramMap.get('caseId') || 'case_midnight_mansion';
    await this.loadBriefing();
  }

  private loadSeq = 0;

  private async loadBriefing(): Promise<void> {
    const seq = ++this.loadSeq;
    const lang = this.i18n.lang();
    const b = await this.api.getBriefing(this.caseId);
    if (seq === this.loadSeq && lang === this.i18n.lang()) {
      this.briefing.set(b);
    }
  }

  async begin(): Promise<void> {
    const b = this.briefing();
    if (!b) return;
    this.starting.set(true);
    try {
      await this.auth.ensureSession();
      const sess = await this.api.createSession(b.id, b.difficulty, this.i18n.lang());
      await this.router.navigate(['/play', sess.id, 'scene']);
    } finally {
      this.starting.set(false);
    }
  }
}
