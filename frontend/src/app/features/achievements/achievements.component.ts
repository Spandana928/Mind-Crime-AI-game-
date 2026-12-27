import { Component, OnInit, effect, inject, signal } from '@angular/core';
import { CommonModule } from '@angular/common';
import { ApiService } from '../../core/services/api.service';
import { I18nService } from '../../core/services/i18n.service';
import { Achievement } from '../../core/models/game.models';

@Component({
  selector: 'mc-achievements',
  standalone: true,
  imports: [CommonModule],
  template: `
    <div class="space-y-6">
      <div>
        <span class="font-meta text-xs uppercase tracking-widest text-[#D4AF37]">{{ i18n.t('serviceHonors') }}</span>
        <h1 class="font-display text-3xl font-bold mt-1">{{ i18n.t('achievementsTitle') }}</h1>
      </div>

      <div class="grid sm:grid-cols-2 lg:grid-cols-3 gap-4">
        @for (a of achievements(); track a.id) {
          <div class="noir-card rounded-xl p-5 border transition-all"
            [ngClass]="a.unlocked ? 'border-[#D4AF37]/60' : 'border-[#293241] opacity-65'">
            <div class="flex items-center justify-between mb-2">
              <span class="text-xl">{{ a.unlocked ? '🏅' : '🔒' }}</span>
              <span class="font-meta text-[10px] text-[#D4AF37]">+{{ a.xp_reward }} XP</span>
            </div>
            <h2 class="font-display text-base font-bold">{{ a.title }}</h2>
            <p class="text-xs text-[#94A3B8] mt-1 leading-relaxed">{{ a.description }}</p>
            <span class="inline-block mt-3 font-meta text-[9px] uppercase tracking-wider px-2 py-0.5 rounded"
              [ngClass]="a.unlocked ? 'bg-[#22C55E]/20 text-[#22C55E]' : 'bg-[#0C1018] text-[#94A3B8]'">
              {{ a.unlocked ? i18n.t('unlocked') : i18n.t('locked') }}
            </span>
          </div>
        }
      </div>
    </div>
  `,
})
export class AchievementsComponent implements OnInit {
  private readonly api = inject(ApiService);
  readonly i18n = inject(I18nService);
  readonly achievements = signal<Achievement[]>([]);

  constructor() {
    effect(() => {
      const _lang = this.i18n.lang();
      if (_lang) this.load();
    });
  }

  async ngOnInit(): Promise<void> {
    await this.load();
  }

  private loadSeq = 0;

  private async load(): Promise<void> {
    const seq = ++this.loadSeq;
    const lang = this.i18n.lang();
    const list = await this.api.getAchievements();
    if (seq === this.loadSeq && lang === this.i18n.lang()) {
      this.achievements.set(list);
    }
  }
}
