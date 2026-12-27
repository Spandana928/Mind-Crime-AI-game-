import { Component, OnInit, effect, inject, signal } from '@angular/core';
import { CommonModule } from '@angular/common';
import { ApiService } from '../../core/services/api.service';
import { I18nService } from '../../core/services/i18n.service';
import { LeaderboardEntry } from '../../core/models/game.models';

@Component({
  selector: 'mc-leaderboard',
  standalone: true,
  imports: [CommonModule],
  template: `
    <div class="space-y-6">
      <div class="flex flex-col sm:flex-row sm:items-end justify-between gap-4">
        <div>
          <span class="font-meta text-xs uppercase tracking-widest text-[#D4AF37]">{{ i18n.t('rankingsLabel') }}</span>
          <h1 class="font-display text-3xl font-bold mt-1">{{ i18n.t('leaderboardTitle') }}</h1>
        </div>
        <div class="flex gap-2">
          @for (s of scopes; track s) {
            <button type="button" class="px-3 py-1.5 rounded-md text-xs font-medium border"
              [ngClass]="scope() === s ? 'bg-[#DC2626]/20 border-[#DC2626] text-white' : 'bg-[#10151F] border-[#293241] text-[#94A3B8]'"
              (click)="load(s)">
              {{ i18n.t(s) }}
            </button>
          }
        </div>
      </div>

      <div class="noir-card rounded-xl overflow-x-auto">
        <table class="w-full text-left text-sm min-w-[600px]">
          <thead class="bg-[#0C1018] font-meta text-[11px] uppercase text-[#D4AF37] border-b border-[#293241]">
            <tr>
              <th class="p-4">{{ i18n.t('rankCol') }}</th>
              <th class="p-4">{{ i18n.t('detectiveCol') }}</th>
              <th class="p-4">{{ i18n.t('titleCol') }}</th>
              <th class="p-4">{{ i18n.t('solvedCol') }}</th>
              <th class="p-4">{{ i18n.t('bestScoreCol') }}</th>
              <th class="p-4 text-right">{{ i18n.t('totalXpCol') }}</th>
            </tr>
          </thead>
          <tbody class="divide-y divide-[#293241]">
            @if (entries().length === 0) {
              <tr><td colspan="6" class="p-8 text-center text-[#94A3B8] text-xs">{{ i18n.t('emptyLeaderboard') }}</td></tr>
            }
            @for (e of entries(); track e.user_id) {
              <tr class="hover:bg-[#171D29]/60 transition-colors">
                <td class="p-4 font-meta font-bold text-[#D4AF37]">#{{ e.rank }}</td>
                <td class="p-4 font-semibold text-[#F8FAFC]">{{ e.username }}</td>
                <td class="p-4 text-xs text-[#94A3B8]">{{ e.detective_rank }}</td>
                <td class="p-4 font-meta text-xs text-[#22C55E]">{{ e.cases_solved }}</td>
                <td class="p-4 font-meta text-xs">{{ e.best_score }}/100</td>
                <td class="p-4 font-meta font-bold text-right text-[#F6E08A]">{{ e.total_xp }} XP</td>
              </tr>
            }
          </tbody>
        </table>
      </div>
    </div>
  `,
})
export class LeaderboardComponent implements OnInit {
  private readonly api = inject(ApiService);
  readonly i18n = inject(I18nService);
  readonly scopes: ('global' | 'weekly' | 'daily')[] = ['global', 'weekly', 'daily'];
  readonly scope = signal<'global' | 'weekly' | 'daily'>('global');
  readonly entries = signal<LeaderboardEntry[]>([]);

  constructor() {
    effect(() => {
      const _lang = this.i18n.lang();
      if (_lang) this.load(this.scope());
    });
  }

  async ngOnInit(): Promise<void> {
    await this.load('global');
  }

  private loadSeq = 0;

  async load(s: 'global' | 'weekly' | 'daily'): Promise<void> {
    this.scope.set(s);
    const seq = ++this.loadSeq;
    const lang = this.i18n.lang();
    const list = await this.api.getLeaderboard(s);
    if (seq === this.loadSeq && lang === this.i18n.lang()) {
      this.entries.set(list);
    }
  }
}
