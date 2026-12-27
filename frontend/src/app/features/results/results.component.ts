import { Component, OnInit, effect, inject, signal } from '@angular/core';
import { CommonModule } from '@angular/common';
import { ActivatedRoute, RouterLink } from '@angular/router';
import { ApiService } from '../../core/services/api.service';
import { AuthService } from '../../core/services/auth.service';
import { I18nService } from '../../core/services/i18n.service';
import { ResultsData } from '../../core/models/game.models';

@Component({
  selector: 'mc-results',
  standalone: true,
  imports: [CommonModule, RouterLink],
  template: `
    @if (results(); as r) {
      <div class="max-w-5xl mx-auto space-y-6">
        <section class="noir-card rounded-xl p-6 sm:p-8 text-center border-2"
          [ngClass]="r.solved_correctly ? 'border-[#22C55E]/60' : 'border-[#DC2626]/60'">
          <span class="dossier-stamp inline-block text-[10px] px-3 py-1 rounded mb-3">
            {{ r.solved_correctly ? i18n.t('truthUncovered') : i18n.t('suspectMissed') }}
          </span>
          <h1 class="font-display text-3xl sm:text-5xl font-extrabold"
            [ngClass]="r.solved_correctly ? 'text-[#22C55E]' : 'text-[#FCA5A5]'">
            {{ r.solved_correctly ? i18n.t('caseSolved') : i18n.t('caseUnsolved') }}
          </h1>
          <p class="font-display text-lg text-[#D4AF37] mt-2">{{ r.score_breakdown.detective_grade }} — {{ r.score_breakdown.final_score }} / 100</p>
          <p class="font-meta text-xs text-[#38BDF8] mt-1">
            +{{ r.score_breakdown.total_xp }} {{ i18n.t('xpEarned') }} ({{ r.score_breakdown.difficulty_multiplier }}×)
          </p>
          <p class="text-sm text-[#CBD5E1] max-w-2xl mx-auto mt-4 leading-relaxed">{{ r.reasoning_feedback }}</p>
        </section>

        <section class="noir-card rounded-xl p-6">
          <h2 class="font-display text-xl font-bold mb-4">{{ i18n.t('scoreBreakdownTitle') }}</h2>
          <div class="grid grid-cols-2 sm:grid-cols-5 gap-3 text-center">
            <div class="p-3 rounded-lg bg-[#0C1018] border border-[#293241]">
              <p class="font-meta text-[10px] text-[#94A3B8] uppercase">{{ i18n.t('culpritPts') }}</p>
              <p class="font-display text-2xl font-bold text-[#F8FAFC] mt-1">{{ r.score_breakdown.culprit_score }}/{{ r.score_breakdown.culprit_max }}</p>
            </div>
            <div class="p-3 rounded-lg bg-[#0C1018] border border-[#293241]">
              <p class="font-meta text-[10px] text-[#94A3B8] uppercase">{{ i18n.t('motivePts') }}</p>
              <p class="font-display text-2xl font-bold text-[#F8FAFC] mt-1">{{ r.score_breakdown.motive_score }}/{{ r.score_breakdown.motive_max }}</p>
            </div>
            <div class="p-3 rounded-lg bg-[#0C1018] border border-[#293241]">
              <p class="font-meta text-[10px] text-[#94A3B8] uppercase">{{ i18n.t('evidencePts') }}</p>
              <p class="font-display text-2xl font-bold text-[#F8FAFC] mt-1">{{ r.score_breakdown.evidence_score }}/{{ r.score_breakdown.evidence_max }}</p>
            </div>
            <div class="p-3 rounded-lg bg-[#0C1018] border border-[#293241]">
              <p class="font-meta text-[10px] text-[#94A3B8] uppercase">{{ i18n.t('reasoningPts') }}</p>
              <p class="font-display text-2xl font-bold text-[#F8FAFC] mt-1">{{ r.score_breakdown.reasoning_score }}/{{ r.score_breakdown.reasoning_max }}</p>
            </div>
            <div class="p-3 rounded-lg bg-[#0C1018] border border-[#293241]">
              <p class="font-meta text-[10px] text-[#94A3B8] uppercase">{{ i18n.t('timelinePts') }}</p>
              <p class="font-display text-2xl font-bold text-[#F8FAFC] mt-1">{{ r.score_breakdown.timeline_score }}/{{ r.score_breakdown.timeline_max }}</p>
            </div>
          </div>
          @if (r.score_breakdown.hint_penalty > 0) {
            <p class="text-xs font-meta text-[#F59E0B] mt-3">{{ i18n.t('hintPenalty') }}: −{{ r.score_breakdown.hint_penalty }}</p>
          }
        </section>

        <div class="grid md:grid-cols-2 gap-6">
          <section class="noir-card rounded-xl p-6 space-y-3">
            <h2 class="font-display text-xl font-bold text-[#D4AF37]">{{ i18n.t('actualTruthTitle') }}</h2>
            <p class="text-xs font-meta text-[#94A3B8]">
              {{ i18n.t('actualCulpritLabel') }}: <strong class="text-[#FCA5A5]">{{ r.actual_culprit.name }}</strong> • {{ i18n.t('yourAccusationLabel') }}: <strong class="text-[#F8FAFC]">{{ r.accused_suspect.name || '—' }}</strong>
            </p>
            <p class="text-xs text-[#CBD5E1]"><strong class="text-[#F8FAFC]">{{ i18n.t('actualMotiveLabel') }}:</strong> {{ r.actual_motive }}</p>
            <p class="text-sm text-[#E2E8F0] leading-relaxed">{{ r.explanation }}</p>
          </section>

          <section class="noir-card rounded-xl p-6 space-y-3">
            <h2 class="font-display text-xl font-bold text-[#D4AF37]">{{ i18n.t('actualTimelineTitle') }}</h2>
            <div class="space-y-2.5 max-h-72 overflow-y-auto pr-1">
              @for (item of r.authoritative_timeline; track item.time) {
                <div class="flex gap-3 text-xs border-l-2 border-[#D4AF37]/50 pl-3 py-0.5">
                  <span class="font-meta text-[#D4AF37] shrink-0">{{ item.time }}</span>
                  <span class="text-[#CBD5E1]">{{ item.event }}</span>
                </div>
              }
            </div>
          </section>
        </div>

        @if (r.missed_evidence.length) {
          <section class="noir-card rounded-xl p-5">
            <h2 class="font-display text-base font-bold text-[#F59E0B] mb-2">{{ i18n.t('missedCluesTitle') }}</h2>
            <ul class="flex flex-wrap gap-2 text-xs">
              @for (m of r.missed_evidence; track m.id) {
                <li class="px-2.5 py-1 rounded bg-[#0C1018] border border-[#F59E0B]/40 text-[#CBD5E1]">{{ m.title }}</li>
              }
            </ul>
          </section>
        }

        <div class="flex flex-wrap justify-center gap-3">
          <a routerLink="/cases" class="btn-crimson">{{ i18n.t('startNewCase') }}</a>
          <a routerLink="/dashboard" class="btn-gold">{{ i18n.t('returnToHq') }}</a>
          <a routerLink="/leaderboard" class="btn-ghost">{{ i18n.t('viewLeaderboard') }}</a>
        </div>
      </div>
    } @else {
      <div class="noir-card rounded-xl p-10 text-center text-sm text-[#94A3B8]">{{ i18n.t('loadingVerdict') }}</div>
    }
  `,
})
export class ResultsComponent implements OnInit {
  private readonly route = inject(ActivatedRoute);
  private readonly api = inject(ApiService);
  private readonly auth = inject(AuthService);
  readonly i18n = inject(I18nService);

  private sessionId = '';
  readonly results = signal<ResultsData | null>(null);

  constructor() {
    effect(() => {
      const _lang = this.i18n.lang();
      if (this.sessionId && _lang) {
        this.loadResults();
      }
    });
  }

  async ngOnInit(): Promise<void> {
    this.sessionId = this.route.parent?.snapshot.paramMap.get('sessionId') || '';
    if (!this.sessionId) return;
    await this.loadResults();
    await this.auth.refreshMe();
  }

  private loadSeq = 0;

  private async loadResults(): Promise<void> {
    const seq = ++this.loadSeq;
    const lang = this.i18n.lang();
    const data = await this.api.getResults(this.sessionId);
    if (seq === this.loadSeq && lang === this.i18n.lang()) {
      this.results.set(data);
    }
  }
}
