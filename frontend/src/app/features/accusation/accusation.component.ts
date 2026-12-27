import { Component, OnInit, effect, inject, signal } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { ActivatedRoute, Router } from '@angular/router';
import { ApiService } from '../../core/services/api.service';
import { AudioService } from '../../core/services/audio.service';
import { ToastService } from '../../core/services/toast.service';
import { I18nService } from '../../core/services/i18n.service';
import { EvidencePublic, SuspectPublic } from '../../core/models/game.models';

@Component({
  selector: 'mc-accusation',
  standalone: true,
  imports: [CommonModule, FormsModule],
  template: `
    <div class="max-w-4xl mx-auto space-y-6">
      <div class="text-center">
        <span class="dossier-stamp inline-block text-[10px] px-3 py-1 rounded mb-2">{{ i18n.t('finalSubmissionStamp') }}</span>
        <h2 class="font-display text-3xl sm:text-4xl font-bold">{{ i18n.t('submitAccusationTitle') }}</h2>
        <p class="text-xs sm:text-sm text-[#94A3B8] mt-1 max-w-xl mx-auto">{{ i18n.t('submitAccusationDesc') }}</p>
      </div>

      <div class="noir-card rounded-xl p-6 sm:p-8 space-y-6 border border-[#DC2626]/35">
        <div>
          <label class="block font-meta text-xs uppercase tracking-widest text-[#D4AF37] mb-3">{{ i18n.t('step1Culprit') }}</label>
          <div class="grid sm:grid-cols-2 gap-3">
            @for (s of suspects(); track s.id) {
              <button
                type="button"
                class="text-left p-4 rounded-lg border transition-all flex items-center gap-3.5"
                [ngClass]="selectedSuspectId === s.id
                  ? 'bg-[#DC2626]/20 border-[#DC2626] text-[#F8FAFC]'
                  : 'bg-[#0C1018] border-[#293241] hover:border-[#D4AF37]/50 text-[#CBD5E1]'"
                (click)="selectedSuspectId = s.id"
              >
                <img
                  [src]="s.avatar_url.startsWith('assets/') ? s.avatar_url : 'assets/characters/michael-carter.jpg'"
                  [alt]="s.name"
                  class="w-12 h-12 rounded-full object-cover border border-[#D4AF37]/50 shrink-0"
                />
                <div>
                  <p class="font-display font-bold text-base">{{ s.name }}</p>
                  <p class="text-xs text-[#94A3B8]">{{ s.relationship_to_victim }} • {{ s.occupation }}</p>
                </div>
              </button>
            }
          </div>
        </div>

        <div>
          <label class="block font-meta text-xs uppercase tracking-widest text-[#D4AF37] mb-2">{{ i18n.t('step2Motive') }}</label>
          <input type="text" [(ngModel)]="motive" class="noir-input" [placeholder]="i18n.t('motivePlaceholder')" />
        </div>

        <div>
          <label class="block font-meta text-xs uppercase tracking-widest text-[#D4AF37] mb-2">{{ i18n.t('step3Evidence') }}</label>
          <div class="grid sm:grid-cols-2 gap-2">
            @for (ev of discoveredEvidence(); track ev.id) {
              <label class="flex items-start gap-2.5 p-3 rounded-lg bg-[#0C1018] border cursor-pointer transition-colors"
                [ngClass]="selectedEvidence.has(ev.id) ? 'border-[#22C55E]/70 bg-[#0D1A16]/60' : 'border-[#293241]'">
                <input type="checkbox" [checked]="selectedEvidence.has(ev.id)" (change)="toggleEvidence(ev.id)" class="mt-1 accent-[#22C55E]" />
                <span class="text-xs">
                  <strong class="text-[#F8FAFC] block">{{ ev.title }}</strong>
                  <span class="text-[#94A3B8] text-[10px]">{{ ev.location_label }}</span>
                </span>
              </label>
            }
          </div>
        </div>

        <div>
          <label class="block font-meta text-xs uppercase tracking-widest text-[#D4AF37] mb-2">{{ i18n.t('step4Reasoning') }}</label>
          <textarea [(ngModel)]="reasoning" rows="4" class="noir-input text-sm" [placeholder]="i18n.t('reasoningPlaceholder')"></textarea>
        </div>

        <div>
          <div class="flex justify-between font-meta text-xs text-[#94A3B8] mb-1">
            <span>{{ i18n.t('confidenceLabel') }}</span>
            <span class="text-[#D4AF37]">{{ confidence }}%</span>
          </div>
          <input type="range" min="10" max="100" [(ngModel)]="confidence" class="w-full accent-[#D4AF37]" />
        </div>

        <div class="flex justify-end gap-3 pt-2 border-t border-[#293241]">
          <button type="button" class="btn-crimson !py-3 !px-6" (click)="openConfirm()" [disabled]="submitting()">
            {{ i18n.t('submitVerdictBtn') }}
          </button>
        </div>
      </div>

      @if (confirming()) {
        <div class="fixed inset-0 z-50 bg-black/75 flex items-center justify-center p-4">
          <div class="noir-card rounded-xl max-w-md w-full p-6 border border-[#DC2626]/60 space-y-4">
            <h3 class="font-display text-xl font-bold text-[#F8FAFC]">{{ i18n.t('confirmTitle') }}</h3>
            <p class="text-xs text-[#CBD5E1] leading-relaxed">{{ i18n.t('confirmBody') }}</p>
            <div class="flex justify-end gap-2">
              <button type="button" class="btn-ghost text-xs" (click)="confirming.set(false)">{{ i18n.t('reviewEvidenceBtn') }}</button>
              <button type="button" class="btn-crimson text-xs" (click)="submitFinal()" [disabled]="submitting()">
                {{ submitting() ? i18n.t('evaluating') : i18n.t('confirmRevealBtn') }}
              </button>
            </div>
          </div>
        </div>
      }
    </div>
  `,
})
export class AccusationComponent implements OnInit {
  private readonly route = inject(ActivatedRoute);
  private readonly router = inject(Router);
  private readonly api = inject(ApiService);
  private readonly audio = inject(AudioService);
  private readonly toast = inject(ToastService);
  readonly i18n = inject(I18nService);

  readonly sessionId = signal('');
  readonly suspects = signal<SuspectPublic[]>([]);
  readonly discoveredEvidence = signal<EvidencePublic[]>([]);
  readonly confirming = signal(false);
  readonly submitting = signal(false);

  selectedSuspectId = '';
  motive = '';
  reasoning = '';
  confidence = 80;
  selectedEvidence = new Set<string>();

  constructor() {
    effect(() => {
      const _lang = this.i18n.lang();
      if (this.sessionId() && _lang) {
        this.loadLists();
      }
    });
  }

  async ngOnInit(): Promise<void> {
    const sid = this.route.parent?.snapshot.paramMap.get('sessionId') || '';
    this.sessionId.set(sid);
    if (!sid) return;
    await this.loadLists();
  }

  private loadSeq = 0;

  private async loadLists(): Promise<void> {
    const seq = ++this.loadSeq;
    const lang = this.i18n.lang();
    const [sus, ev] = await Promise.all([this.api.getSuspects(this.sessionId()), this.api.getEvidence(this.sessionId())]);
    if (seq !== this.loadSeq || lang !== this.i18n.lang()) return;
    this.suspects.set(sus);
    this.discoveredEvidence.set(ev.filter((i) => i.discovered));
  }

  toggleEvidence(id: string): void {
    if (this.selectedEvidence.has(id)) this.selectedEvidence.delete(id);
    else this.selectedEvidence.add(id);
  }

  openConfirm(): void {
    if (!this.selectedSuspectId || this.motive.trim().length < 3 || this.reasoning.trim().length < 10) {
      this.toast.warning(this.i18n.t('submitAccusationDesc'));
      return;
    }
    this.confirming.set(true);
  }

  async submitFinal(): Promise<void> {
    this.submitting.set(true);
    try {
      const res = await this.api.submitAccusation(this.sessionId(), {
        accused_suspect_id: this.selectedSuspectId,
        motive: this.motive,
        evidence_ids: Array.from(this.selectedEvidence),
        reasoning: this.reasoning,
        reconstructed_summary: '',
        confidence: this.confidence,
      });
      this.audio.playVerdict(res.solved_correctly);
      await this.router.navigate(['/play', this.sessionId(), 'results']);
    } catch (err: unknown) {
      const msg = (err as { error?: { detail?: string } })?.error?.detail || 'Submission failed.';
      this.toast.error(msg);
      this.confirming.set(false);
    } finally {
      this.submitting.set(false);
    }
  }
}
