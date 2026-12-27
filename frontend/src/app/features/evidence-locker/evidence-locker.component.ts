import { Component, OnInit, computed, effect, inject, signal } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { ActivatedRoute } from '@angular/router';
import { ApiService } from '../../core/services/api.service';
import { ToastService } from '../../core/services/toast.service';
import { I18nService } from '../../core/services/i18n.service';
import { EvidencePublic } from '../../core/models/game.models';

@Component({
  selector: 'mc-evidence-locker',
  standalone: true,
  imports: [CommonModule, FormsModule],
  template: `
    <div class="space-y-5">
      <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3">
        <div>
          <h2 class="font-display text-2xl font-bold">{{ i18n.t('evidenceLockerTitle') }}</h2>
          <p class="text-xs text-[#94A3B8]">
            {{ discoveredCount() }} / {{ evidence().length }} {{ i18n.t('evidenceLockerDesc') }}
          </p>
        </div>
        <div class="flex items-center gap-2">
          <input type="text" [(ngModel)]="search" class="noir-input !w-56" [placeholder]="i18n.t('searchPlaceholder')" />
        </div>
      </div>

      <div class="grid lg:grid-cols-12 gap-5">
        <div class="lg:col-span-7 grid sm:grid-cols-2 gap-3 content-start">
          @for (ev of filtered(); track ev.id) {
            <button
              type="button"
              class="text-left noir-card rounded-xl p-4 border transition-all"
              [ngClass]="selected()?.id === ev.id ? 'border-[#D4AF37]' : 'border-[#293241] hover:border-[#94A3B8]/50'"
              (click)="select(ev)"
            >
              <div class="flex items-center justify-between gap-2 mb-1.5">
                <span class="font-meta text-[9px] uppercase tracking-wider px-1.5 py-0.5 rounded"
                  [ngClass]="ev.discovered ? 'bg-[#22C55E]/15 text-[#22C55E]' : 'bg-[#293241] text-[#94A3B8]'">
                  {{ ev.discovered ? ev.category.replace('_', ' ') : i18n.t('lockedLabel') }}
                </span>
                <span class="font-meta text-[10px] text-[#94A3B8]">{{ ev.location_label }}</span>
              </div>
              <h3 class="font-semibold text-sm text-[#F8FAFC]">{{ ev.discovered ? ev.title : i18n.t('undiscoveredExhibit') }}</h3>
              <p class="text-xs text-[#94A3B8] mt-1 line-clamp-2">
                {{ ev.discovered ? ev.description : i18n.t('undiscoveredHint') }}
              </p>
            </button>
          }
        </div>

        <aside class="lg:col-span-5 noir-card rounded-xl p-5 h-fit sticky top-32">
          @if (selected(); as ev) {
            @if (ev.discovered) {
              <div class="space-y-4">
                <div>
                  <span class="font-meta text-[10px] uppercase tracking-widest text-[#D4AF37]">
                    {{ ev.category.replace('_', ' ') }} • {{ ev.location_label }}
                  </span>
                  <h3 class="font-display text-xl font-bold mt-1">{{ ev.title }}</h3>
                  <p class="text-xs text-[#CBD5E1] mt-2 leading-relaxed">{{ ev.description }}</p>
                </div>

                @if (ev.document_text) {
                  <div class="evidence-paper rounded-lg p-4 text-xs leading-relaxed">{{ ev.document_text }}</div>
                }

                <div>
                  <label class="block font-meta text-[10px] uppercase text-[#94A3B8] mb-1">{{ i18n.t('privateNoteLabel') }}</label>
                  <textarea [(ngModel)]="noteDraft" rows="3" class="noir-input text-xs" [placeholder]="i18n.t('notePlaceholder')"></textarea>
                  <button type="button" class="btn-gold !py-1.5 !px-3.5 text-xs mt-2" (click)="saveNote()">{{ i18n.t('saveNoteBtn') }}</button>
                </div>
              </div>
            } @else {
              <p class="text-sm text-[#94A3B8] py-8 text-center">🔒 {{ i18n.t('inspectFirstHint') }}</p>
            }
          } @else {
            <p class="text-sm text-[#94A3B8] py-8 text-center">{{ i18n.t('selectExhibitHint') }}</p>
          }
        </aside>
      </div>
    </div>
  `,
})
export class EvidenceLockerComponent implements OnInit {
  private readonly route = inject(ActivatedRoute);
  private readonly api = inject(ApiService);
  private readonly toast = inject(ToastService);
  readonly i18n = inject(I18nService);

  readonly sessionId = signal('');
  readonly evidence = signal<EvidencePublic[]>([]);
  readonly selected = signal<EvidencePublic | null>(null);
  search = '';
  noteDraft = '';

  readonly discoveredCount = computed(() => this.evidence().filter((e) => e.discovered).length);

  constructor() {
    effect(() => {
      const _lang = this.i18n.lang();
      if (this.sessionId() && _lang) {
        this.loadEvidence(this.selected()?.id);
      }
    });
  }

  filtered(): EvidencePublic[] {
    const q = this.search.trim().toLowerCase();
    return this.evidence().filter(
      (e) =>
        !q ||
        (e.discovered && (e.title.toLowerCase().includes(q) || e.description.toLowerCase().includes(q) || e.category.toLowerCase().includes(q)))
    );
  }

  async ngOnInit(): Promise<void> {
    const sid = this.route.parent?.snapshot.paramMap.get('sessionId') || '';
    this.sessionId.set(sid);
    if (!sid) return;
    await this.loadEvidence();
  }

  private loadSeq = 0;

  private async loadEvidence(keepId?: string): Promise<void> {
    const seq = ++this.loadSeq;
    const lang = this.i18n.lang();
    const list = await this.api.getEvidence(this.sessionId());
    if (seq !== this.loadSeq || lang !== this.i18n.lang()) return;
    this.evidence.set(list);
    const target = list.find((e) => e.id === keepId) || list.find((e) => e.discovered) || list[0] || null;
    if (target) this.select(target);
  }

  select(ev: EvidencePublic): void {
    this.selected.set(ev);
    this.noteDraft = ev.player_note || '';
  }

  async saveNote(): Promise<void> {
    const ev = this.selected();
    if (!ev) return;
    const updated = await this.api.updateEvidenceNote(this.sessionId(), ev.id, this.noteDraft);
    this.evidence.update((list) => list.map((i) => (i.id === updated.id ? updated : i)));
    this.selected.set(updated);
    this.toast.success(this.i18n.t('saveNoteBtn'));
  }
}
