import { AfterViewInit, Component, ElementRef, OnInit, ViewChild, effect, inject, signal } from '@angular/core';
import { CommonModule } from '@angular/common';
import { Router, RouterLink } from '@angular/router';
import { Chart, registerables } from 'chart.js';
import { ApiService } from '../../core/services/api.service';
import { AuthService } from '../../core/services/auth.service';
import { ToastService } from '../../core/services/toast.service';
import { I18nService } from '../../core/services/i18n.service';
import { CaseBriefing, SessionSummary, UserStatistics } from '../../core/models/game.models';

Chart.register(...registerables);

@Component({
  selector: 'mc-dashboard',
  standalone: true,
  imports: [CommonModule, RouterLink],
  template: `
    <div class="space-y-6">
      <!-- Top Detective Identity Banner -->
      <section class="noir-card rounded-xl p-6 flex flex-col md:flex-row md:items-center justify-between gap-6 border-l-4 border-l-[#DC2626]">
        <div class="flex items-center gap-4">
          <div class="w-16 h-16 rounded-full bg-[#DC2626]/20 border-2 border-[#D4AF37]/60 flex items-center justify-center font-display text-2xl font-bold text-[#F6E08A] shrink-0">
            {{ (auth.user()?.username || 'D').slice(0, 1).toUpperCase() }}
          </div>
          <div>
            <span class="font-meta text-[10px] uppercase tracking-widest text-[#D4AF37]">
              {{ stats()?.detective_rank || auth.user()?.detective_rank || i18n.t('diff_rookie') }}
              @if (auth.user()?.is_guest) { • {{ i18n.t('guestClearance') }} }
            </span>
            <h1 class="font-display text-2xl sm:text-3xl font-bold">{{ auth.user()?.username || 'Detective' }}</h1>
            <div class="mt-2 w-56 sm:w-72">
              <div class="flex justify-between text-[10px] font-meta text-[#94A3B8] mb-1">
                <span>{{ stats()?.total_xp ?? auth.user()?.total_xp ?? 0 }} XP</span>
                <span>{{ i18n.t('nextRank') }}: {{ stats()?.next_rank || '' }}</span>
              </div>
              <div class="h-1.5 rounded-full bg-[#0C1018] overflow-hidden border border-[#293241]">
                <div class="h-full bg-gradient-to-r from-[#DC2626] to-[#D4AF37]" [style.width.%]="stats()?.rank_progress_pct || 8"></div>
              </div>
            </div>
          </div>
        </div>

        <div class="flex flex-wrap gap-2.5">
          <a routerLink="/cases" class="btn-crimson">{{ i18n.t('newInvestigation') }}</a>
          <button type="button" class="btn-gold" (click)="launchDaily()" [disabled]="!dailyCase()">📅 {{ i18n.t('dailyChallenge') }}</button>
          <a routerLink="/settings" class="btn-ghost">{{ i18n.t('settings') }}</a>
        </div>
      </section>

      <!-- KPI Metrics -->
      <section class="grid grid-cols-2 lg:grid-cols-4 gap-4">
        <div class="noir-card rounded-lg p-4">
          <p class="font-meta text-[10px] uppercase text-[#94A3B8]">{{ i18n.t('casesSolved') }}</p>
          <p class="font-display text-3xl font-bold text-[#22C55E] mt-1">{{ stats()?.cases_solved ?? 0 }}</p>
        </div>
        <div class="noir-card rounded-lg p-4">
          <p class="font-meta text-[10px] uppercase text-[#94A3B8]">{{ i18n.t('casesFailed') }}</p>
          <p class="font-display text-3xl font-bold text-[#DC2626] mt-1">{{ stats()?.cases_failed ?? 0 }}</p>
        </div>
        <div class="noir-card rounded-lg p-4">
          <p class="font-meta text-[10px] uppercase text-[#94A3B8]">{{ i18n.t('solveAccuracy') }}</p>
          <p class="font-display text-3xl font-bold text-[#D4AF37] mt-1">{{ stats()?.accuracy_percentage ?? 0 }}%</p>
        </div>
        <div class="noir-card rounded-lg p-4">
          <p class="font-meta text-[10px] uppercase text-[#94A3B8]">{{ i18n.t('evidenceLogged') }}</p>
          <p class="font-display text-3xl font-bold text-[#38BDF8] mt-1">{{ stats()?.total_evidence_found ?? 0 }}</p>
        </div>
      </section>

      <div class="grid lg:grid-cols-12 gap-6">
        <section class="lg:col-span-7 noir-card rounded-xl p-5">
          <div class="flex items-center justify-between mb-4">
            <h2 class="font-display text-lg font-bold">{{ i18n.t('caseLedger') }}</h2>
            <a routerLink="/cases" class="text-xs text-[#D4AF37] hover:underline">{{ i18n.t('browseAll') }}</a>
          </div>

          @if (sessions().length === 0) {
            <div class="py-10 text-center border border-dashed border-[#293241] rounded-lg">
              <p class="text-sm text-[#94A3B8] mb-3">{{ i18n.t('noActiveDossiers') }}</p>
              <button type="button" class="btn-crimson text-xs" (click)="launchFlagship()">
                {{ i18n.t('openFlagship') }}
              </button>
            </div>
          } @else {
            <div class="space-y-3">
              @for (s of sessions().slice(0, 6); track s.id) {
                <div class="p-4 rounded-lg bg-[#0C1018] border border-[#293241] flex flex-col sm:flex-row sm:items-center justify-between gap-3">
                  <div>
                    <div class="flex items-center gap-2">
                      <span class="font-meta text-[10px] text-[#D4AF37]">{{ s.case_number }}</span>
                      <span class="text-[10px] font-meta uppercase px-1.5 py-0.5 rounded"
                        [ngClass]="{
                          'bg-[#38BDF8]/15 text-[#38BDF8]': s.status === 'active',
                          'bg-[#22C55E]/15 text-[#22C55E]': s.status === 'completed' && s.solved_correctly,
                          'bg-[#DC2626]/15 text-[#FCA5A5]': s.status === 'completed' && !s.solved_correctly
                        }">
                        {{ s.status === 'completed' ? (s.solved_correctly ? i18n.t('solved') : i18n.t('unsolved')) : i18n.t('active') }}
                      </span>
                    </div>
                    <h3 class="font-semibold text-sm text-[#F8FAFC] mt-0.5">{{ s.case_title }}</h3>
                    <p class="text-[11px] font-meta text-[#94A3B8]">
                      {{ i18n.t('evidence') }} {{ s.discovered_evidence_count }}/{{ s.total_evidence_count }} • {{ i18n.difficultyLabel(s.difficulty) }}
                      @if (s.final_score !== null && s.final_score !== undefined) { • {{ s.final_score }}/100 }
                    </p>
                  </div>
                  <a
                    [routerLink]="s.status === 'completed' ? ['/play', s.id, 'results'] : ['/play', s.id, 'scene']"
                    class="btn-ghost text-xs shrink-0"
                  >
                    {{ s.status === 'completed' ? i18n.t('reviewVerdict') : i18n.t('resumeCase') }}
                  </a>
                </div>
              }
            </div>
          }
        </section>

        <section class="lg:col-span-5 space-y-6">
          @if (dailyCase(); as dc) {
            <div class="noir-card rounded-xl p-5 border border-[#D4AF37]/35">
              <span class="font-meta text-[10px] uppercase tracking-widest text-[#D4AF37]">{{ i18n.t('dailyChallenge') }} • {{ dailyDate() }}</span>
              <h2 class="font-display text-lg font-bold mt-1">{{ dc.title }}</h2>
              <p class="text-xs text-[#94A3B8] mt-1 line-clamp-2">{{ dc.briefing }}</p>
              <div class="mt-4 flex items-center justify-between">
                <span class="font-meta text-[11px] text-[#38BDF8] uppercase">{{ i18n.categoryLabel(dc.category) }}</span>
                <button type="button" class="btn-gold !py-1.5 !px-3.5 text-xs" (click)="launchDaily()">
                  {{ dailyCompleted() ? i18n.t('replayDaily') : i18n.t('acceptChallenge') }}
                </button>
              </div>
            </div>
          }

          <div class="noir-card rounded-xl p-5">
            <h2 class="font-display text-base font-bold mb-3">{{ i18n.t('recentScores') }}</h2>
            <div class="h-44 relative">
              <canvas #scoreChart></canvas>
            </div>
          </div>
        </section>
      </div>
    </div>
  `,
})
export class DashboardComponent implements OnInit, AfterViewInit {
  @ViewChild('scoreChart') chartRef?: ElementRef<HTMLCanvasElement>;
  private readonly api = inject(ApiService);
  private readonly router = inject(Router);
  private readonly toast = inject(ToastService);
  readonly auth = inject(AuthService);
  readonly i18n = inject(I18nService);

  readonly stats = signal<UserStatistics | null>(null);
  readonly sessions = signal<SessionSummary[]>([]);
  readonly dailyCase = signal<CaseBriefing | null>(null);
  readonly dailyDate = signal('');
  readonly dailyCompleted = signal(false);
  private chart?: Chart;

  constructor() {
    effect(() => {
      const _lang = this.i18n.lang();
      if (_lang) {
        this.loadData();
      }
    });
  }

  async ngOnInit(): Promise<void> {
    await this.loadData();
  }

  ngAfterViewInit(): void {
    const s = this.stats();
    if (s) this.renderChart(s);
  }

  private loadSeq = 0;

  private async loadData(): Promise<void> {
    const seq = ++this.loadSeq;
    const lang = this.i18n.lang();
    try {
      const [stats, sessions, daily] = await Promise.all([
        this.api.getStatistics(),
        this.api.listSessions(),
        this.api.getDailyChallenge(),
      ]);
      if (seq !== this.loadSeq || lang !== this.i18n.lang()) return;
      this.stats.set(stats);
      this.sessions.set(sessions);
      this.dailyCase.set(daily.case);
      this.dailyDate.set(daily.challenge_date);
      this.dailyCompleted.set(daily.completed_by_user);
      this.renderChart(stats);
    } catch {
      this.toast.error('Unable to sync headquarters telemetry.');
    }
  }

  private renderChart(stats: UserStatistics): void {
    if (!this.chartRef?.nativeElement) return;
    this.chart?.destroy();
    const labels = stats.recent_scores.length ? stats.recent_scores.map((r) => r.title.slice(0, 14)) : ['—'];
    const values = stats.recent_scores.length ? stats.recent_scores.map((r) => r.score) : [0];
    this.chart = new Chart(this.chartRef.nativeElement, {
      type: 'bar',
      data: {
        labels,
        datasets: [
          {
            label: 'Score / 100',
            data: values,
            backgroundColor: values.map((v) => (v >= 70 ? 'rgba(212, 175, 55, 0.7)' : 'rgba(220, 38, 38, 0.65)')),
            borderRadius: 6,
          },
        ],
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: { legend: { display: false } },
        scales: {
          y: { beginAtZero: true, max: 100, grid: { color: '#293241' }, ticks: { color: '#94A3B8' } },
          x: { grid: { display: false }, ticks: { color: '#94A3B8', font: { size: 10 } } },
        },
      },
    });
  }

  async launchFlagship(): Promise<void> {
    const s = await this.api.createSession('case_midnight_mansion', 'detective', this.i18n.lang());
    await this.router.navigate(['/play', s.id, 'scene']);
  }

  async launchDaily(): Promise<void> {
    const dc = this.dailyCase();
    if (!dc) return;
    const s = await this.api.createSession(dc.id, dc.difficulty, this.i18n.lang());
    await this.router.navigate(['/play', s.id, 'scene']);
  }
}
