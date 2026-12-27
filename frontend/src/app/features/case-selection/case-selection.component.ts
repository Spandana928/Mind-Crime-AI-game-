import { Component, OnInit, effect, inject, signal } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormBuilder, ReactiveFormsModule } from '@angular/forms';
import { Router, RouterLink } from '@angular/router';
import { ApiService } from '../../core/services/api.service';
import { AuthService } from '../../core/services/auth.service';
import { ToastService } from '../../core/services/toast.service';
import { I18nService } from '../../core/services/i18n.service';
import { CaseSummary } from '../../core/models/game.models';

@Component({
  selector: 'mc-case-selection',
  standalone: true,
  imports: [CommonModule, ReactiveFormsModule, RouterLink],
  template: `
    <div class="space-y-8">
      <div class="flex flex-col sm:flex-row sm:items-end justify-between gap-4">
        <div>
          <span class="font-meta text-xs uppercase tracking-widest text-[#DC2626]">{{ i18n.t('caseArchives') }}</span>
          <h1 class="font-display text-3xl font-bold mt-1">{{ i18n.t('selectOrGenerate') }}</h1>
        </div>

        <button type="button" class="btn-gold text-xs" (click)="showGenerator.set(!showGenerator())">
          ✨ {{ showGenerator() ? i18n.t('hideGenerator') : i18n.t('showGenerator') }}
        </button>
      </div>

      <!-- Immersive Real-Stage Generation Overlay -->
      @if (generating()) {
        <div class="noir-card rounded-xl p-6 border border-[#D4AF37]/60 flex items-center gap-4">
          <div class="w-9 h-9 rounded-full border-2 border-[#D4AF37] border-t-transparent animate-spin shrink-0"></div>
          <div>
            <p class="font-display text-base font-bold text-[#F6E08A]">{{ generationStage() }}</p>
            <p class="font-meta text-[11px] text-[#94A3B8]">{{ i18n.t('genStep3') }}</p>
          </div>
        </div>
      }

      <!-- Custom Mystery Generator Form -->
      @if (showGenerator()) {
        <form [formGroup]="genForm" (ngSubmit)="generateCustom()" class="noir-card rounded-xl p-6 border border-[#D4AF37]/40 space-y-4">
          <h2 class="font-display text-lg font-bold text-[#F6E08A]">{{ i18n.t('customTitle') }}</h2>

          <div class="grid sm:grid-cols-2 lg:grid-cols-3 gap-4">
            <div>
              <label class="block text-xs text-[#94A3B8] mb-1">{{ i18n.t('mysteryTitleOpt') }}</label>
              <input type="text" formControlName="title" class="noir-input" />
            </div>
            <div>
              <label class="block text-xs text-[#94A3B8] mb-1">{{ i18n.t('categoryLabel') }}</label>
              <select formControlName="category" class="noir-input">
                @for (cat of categoryKeys; track cat) {
                  <option [value]="cat">{{ i18n.categoryLabel(cat) }}</option>
                }
              </select>
            </div>
            <div>
              <label class="block text-xs text-[#94A3B8] mb-1">{{ i18n.t('difficultyLabel') }}</label>
              <select formControlName="difficulty" class="noir-input">
                <option value="rookie">{{ i18n.difficultyLabel('rookie') }} (1.0× XP)</option>
                <option value="detective">{{ i18n.difficultyLabel('detective') }} (1.5× XP)</option>
                <option value="expert">{{ i18n.difficultyLabel('expert') }} (2.0× XP)</option>
                <option value="legendary">{{ i18n.difficultyLabel('legendary') }} (3.0× XP)</option>
              </select>
            </div>
            <div>
              <label class="block text-xs text-[#94A3B8] mb-1">{{ i18n.t('locationLabel') }}</label>
              <input type="text" formControlName="location" class="noir-input" />
            </div>
            <div>
              <label class="block text-xs text-[#94A3B8] mb-1">{{ i18n.t('timePeriodLabel') }}</label>
              <input type="text" formControlName="time_period" class="noir-input" />
            </div>
            <div>
              <label class="block text-xs text-[#94A3B8] mb-1">{{ i18n.t('suspectCountLabel') }}</label>
              <input type="number" min="3" max="8" formControlName="suspect_count" class="noir-input" />
            </div>
          </div>

          <div>
            <label class="block text-xs text-[#94A3B8] mb-1">{{ i18n.t('storyPrefsLabel') }}</label>
            <input type="text" formControlName="story_preferences" class="noir-input" />
          </div>

          <div class="flex justify-end">
            <button type="submit" class="btn-crimson" [disabled]="generating()">
              {{ generating() ? i18n.t('generating') : i18n.t('generateNewMystery') }}
            </button>
          </div>
        </form>
      }

      <!-- Category Sections — EVERY Category has its own "Generate a New Mystery" button! -->
      @for (cat of categoryKeys; track cat) {
        <section class="space-y-4">
          <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 border-b border-[#293241] pb-2.5">
            <div class="flex items-center gap-2.5">
              <span class="text-lg">{{ categoryIcon(cat) }}</span>
              <h2 class="font-display text-xl font-bold text-[#F8FAFC]">{{ i18n.categoryLabel(cat) }}</h2>
              <span class="font-meta text-[11px] text-[#94A3B8]">({{ casesByCategory(cat).length }})</span>
            </div>

            <button
              type="button"
              class="btn-gold !py-1.5 !px-4 text-xs shrink-0 whitespace-nowrap"
              (click)="generateForCategory(cat)"
              [disabled]="generating()"
            >
              ✨ {{ generatingCat() === cat ? i18n.t('generating') : i18n.t('generateNewMystery') }}
            </button>
          </div>

          <div class="grid md:grid-cols-2 lg:grid-cols-3 gap-5">
            @for (c of casesByCategory(cat); track c.id) {
              <article class="noir-card rounded-xl p-5 flex flex-col justify-between hover:border-[#D4AF37]/50 transition-all">
                <div>
                  <div class="flex items-center justify-between gap-2 mb-2">
                    <span class="font-meta text-[10px] text-[#D4AF37]">{{ c.case_number }}</span>
                    <div class="flex gap-1.5">
                      @if (c.is_curated) {
                        <span class="font-meta text-[9px] uppercase px-1.5 py-0.5 rounded bg-[#22C55E]/15 text-[#22C55E]">{{ i18n.t('curated') }}</span>
                      }
                      @if (c.is_mock_generated) {
                        <span class="font-meta text-[9px] uppercase px-1.5 py-0.5 rounded bg-[#38BDF8]/15 text-[#38BDF8]">{{ i18n.t('demoAi') }}</span>
                      }
                      <span class="font-meta text-[9px] uppercase px-1.5 py-0.5 rounded bg-[#171D29] border border-[#293241] text-[#94A3B8]">
                        {{ i18n.difficultyLabel(c.difficulty) }}
                      </span>
                    </div>
                  </div>
                  <h3 class="font-display text-lg font-bold text-[#F8FAFC]">{{ c.title }}</h3>
                  <p class="text-xs text-[#94A3B8] mt-1">📍 {{ c.location }}</p>
                  <p class="text-[11px] font-meta text-[#94A3B8] mt-3">
                    {{ c.suspect_count }} {{ i18n.t('suspectsCol') }} • {{ c.evidence_count }} {{ i18n.t('evidence') }}
                  </p>
                </div>

                <div class="mt-5 pt-4 border-t border-[#293241] flex items-center justify-between gap-2">
                  <a [routerLink]="['/briefing', c.id]" class="btn-ghost !py-1.5 !px-3 text-xs">{{ i18n.t('readBriefing') }}</a>
                  <button type="button" class="btn-crimson !py-1.5 !px-4 text-xs" (click)="startCase(c)">
                    {{ i18n.t('investigateBtn') }}
                  </button>
                </div>
              </article>
            } @empty {
              <div class="md:col-span-2 lg:col-span-3 noir-card rounded-xl p-5 border border-dashed border-[#293241] flex flex-col sm:flex-row sm:items-center justify-between gap-3">
                <p class="text-xs text-[#94A3B8]">{{ i18n.categoryLabel(cat) }} — click "{{ i18n.t('generateNewMystery') }}" to create a brand-new unique case.</p>
                <button
                  type="button"
                  class="btn-crimson !py-1.5 !px-4 text-xs shrink-0"
                  (click)="generateForCategory(cat)"
                  [disabled]="generating()"
                >
                  {{ i18n.t('generateNewMystery') }}
                </button>
              </div>
            }
          </div>
        </section>
      }
    </div>
  `,
})
export class CaseSelectionComponent implements OnInit {
  private readonly api = inject(ApiService);
  private readonly auth = inject(AuthService);
  private readonly router = inject(Router);
  private readonly fb = inject(FormBuilder);
  private readonly toast = inject(ToastService);
  readonly i18n = inject(I18nService);

  readonly cases = signal<CaseSummary[]>([]);
  readonly showGenerator = signal(false);
  readonly generating = signal(false);
  readonly generatingCat = signal('');
  readonly generationStage = signal('');
  private loadSeq = 0;

  readonly categoryKeys = [
    'murder_mystery',
    'grand_theft',
    'missing_person',
    'cybercrime',
    'corporate_conspiracy',
    'supernatural',
    'cold_case',
  ];

  readonly genForm = this.fb.nonNullable.group({
    title: [''],
    category: ['murder_mystery'],
    difficulty: ['detective'],
    location: [''],
    time_period: ['Present Day'],
    suspect_count: [4],
    story_preferences: [''],
  });

  constructor() {
    effect(() => {
      const _lang = this.i18n.lang();
      if (_lang) {
        this.loadCases();
      }
    });
  }

  async ngOnInit(): Promise<void> {
    await this.loadCases();
  }

  categoryIcon(cat: string): string {
    const icons: Record<string, string> = {
      murder_mystery: '🕯️',
      grand_theft: '💎',
      missing_person: '🔎',
      cybercrime: '💻',
      corporate_conspiracy: '🏢',
      supernatural: '🌙',
      cold_case: '🗄️',
    };
    return icons[cat] || '📁';
  }

  casesByCategory(cat: string): CaseSummary[] {
    return this.cases().filter((c) => c.category === cat);
  }

  async loadCases(): Promise<void> {
    const seq = ++this.loadSeq;
    const lang = this.i18n.lang();
    const list = await this.api.listCases();
    if (seq === this.loadSeq && lang === this.i18n.lang()) {
      this.cases.set(list);
    }
  }

  async startCase(c: CaseSummary): Promise<void> {
    await this.auth.ensureSession();
    const s = await this.api.createSession(c.id, c.difficulty, this.i18n.lang());
    await this.router.navigate(['/play', s.id, 'scene']);
  }

  async generateForCategory(category: string): Promise<void> {
    if (this.generating()) return;
    this.generating.set(true);
    this.generatingCat.set(category);
    this.generationStage.set(this.i18n.t('genStep1'));
    try {
      await this.auth.ensureSession();
      this.generationStage.set(this.i18n.t('genStep2'));
      const difficulty = this.genForm.getRawValue().difficulty || 'detective';
      const created = await this.api.generateCase({
        category,
        difficulty,
        language: this.i18n.lang(),
        suspect_count: difficulty === 'rookie' ? 3 : 4,
      });
      this.generationStage.set(this.i18n.t('genStep5'));
      await this.loadCases();
      this.toast.success(`${this.i18n.t('genStep5')} ${created.title}`);
      await this.router.navigate(['/briefing', created.id]);
    } catch (err: unknown) {
      const msg = (err as { error?: { detail?: string } })?.error?.detail || 'Could not generate a unique mystery right now. Please try again.';
      this.toast.error(msg);
    } finally {
      this.generating.set(false);
      this.generatingCat.set('');
    }
  }

  async generateCustom(): Promise<void> {
    if (this.generating()) return;
    this.generating.set(true);
    this.generationStage.set(this.i18n.t('genStep1'));
    try {
      await this.auth.ensureSession();
      const raw = this.genForm.getRawValue();
      this.generationStage.set(this.i18n.t('genStep4'));
      const created = await this.api.generateCase({
        title: raw.title || undefined,
        category: raw.category,
        difficulty: raw.difficulty,
        language: this.i18n.lang(),
        location: raw.location || undefined,
        time_period: raw.time_period,
        suspect_count: raw.suspect_count,
        story_preferences: raw.story_preferences || undefined,
      });
      await this.loadCases();
      this.toast.success(`${this.i18n.t('genStep5')} ${created.title}`);
      await this.router.navigate(['/briefing', created.id]);
    } catch (err: unknown) {
      const msg = (err as { error?: { detail?: string } })?.error?.detail || 'Unable to generate custom case right now.';
      this.toast.error(msg);
    } finally {
      this.generating.set(false);
    }
  }
}
