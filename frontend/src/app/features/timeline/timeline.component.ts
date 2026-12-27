import { Component, OnInit, effect, inject, signal } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { ActivatedRoute } from '@angular/router';
import { ApiService } from '../../core/services/api.service';
import { ToastService } from '../../core/services/toast.service';
import { I18nService } from '../../core/services/i18n.service';
import { ContradictionItem, EvidencePublic, SuspectPublic, TimelineEvent } from '../../core/models/game.models';

@Component({
  selector: 'mc-timeline',
  standalone: true,
  imports: [CommonModule, FormsModule],
  template: `
    <div class="grid lg:grid-cols-12 gap-5">
      <div class="lg:col-span-8 space-y-4">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2">
          <div>
            <h2 class="font-display text-2xl font-bold">{{ i18n.t('timelineTitle') }}</h2>
            <p class="text-xs text-[#94A3B8]">{{ i18n.t('timelineDesc') }}</p>
          </div>
          <button type="button" class="btn-gold text-xs shrink-0" (click)="runContradictionScan()">⚡ {{ i18n.t('scanContradictions') }}</button>
        </div>

        <div class="noir-card rounded-xl p-4 space-y-3">
          <div class="grid sm:grid-cols-4 gap-3">
            <input type="text" [(ngModel)]="newTime" class="noir-input text-xs" [placeholder]="i18n.t('timePlaceholder')" />
            <input type="text" [(ngModel)]="newDesc" class="noir-input sm:col-span-2 text-xs" [placeholder]="i18n.t('eventPlaceholder')" />
            <select [(ngModel)]="newStatus" class="noir-input text-xs">
              <option value="confirmed">{{ i18n.statusLabel('confirmed') }}</option>
              <option value="theory">{{ i18n.statusLabel('theory') }}</option>
              <option value="conflict">{{ i18n.statusLabel('conflict') }}</option>
              <option value="uncertain">{{ i18n.statusLabel('uncertain') }}</option>
            </select>
          </div>
          <div class="flex justify-end">
            <button type="button" class="btn-crimson !py-1.5 !px-4 text-xs" (click)="addEvent()">{{ i18n.t('addTimelineBtn') }}</button>
          </div>
        </div>

        <div class="space-y-3">
          @if (events().length === 0) {
            <div class="noir-card rounded-xl p-8 text-center text-sm text-[#94A3B8] border border-dashed border-[#293241]">
              {{ i18n.t('emptyTimeline') }}
            </div>
          }
          @for (ev of events(); track $index) {
            <div class="noir-card rounded-lg p-4 flex items-start justify-between gap-4 border-l-4"
              [ngClass]="{
                'border-l-[#22C55E]': ev.status === 'confirmed',
                'border-l-[#DC2626]': ev.status === 'conflict',
                'border-l-[#D4AF37]': ev.status === 'theory',
                'border-l-[#38BDF8]': ev.status === 'uncertain'
              }">
              <div class="flex items-start gap-4">
                <span class="font-meta text-xs font-semibold text-[#D4AF37] whitespace-nowrap min-w-[72px]">{{ ev.event_time }}</span>
                <div>
                  <p class="text-sm text-[#F8FAFC]">{{ ev.event_description }}</p>
                  <span class="font-meta text-[9px] uppercase text-[#94A3B8]">{{ i18n.statusLabel(ev.status) }}</span>
                </div>
              </div>
              <div class="flex items-center gap-1 shrink-0">
                <button type="button" class="btn-ghost !px-2 !py-1 text-xs" (click)="move($index, -1)" [disabled]="$index === 0">↑</button>
                <button type="button" class="btn-ghost !px-2 !py-1 text-xs" (click)="move($index, 1)" [disabled]="$index === events().length - 1">↓</button>
                <button type="button" class="btn-ghost !px-2 !py-1 text-xs text-[#FCA5A5]" (click)="remove($index)">✕</button>
              </div>
            </div>
          }
        </div>
      </div>

      <aside class="lg:col-span-4 space-y-4">
        <div class="noir-card rounded-xl p-4">
          <h3 class="font-meta text-[11px] uppercase tracking-widest text-[#DC2626] mb-3">{{ i18n.t('contradictionsTitle') }}</h3>
          @if (contradictions().length === 0) {
            <p class="text-xs text-[#94A3B8]">{{ i18n.t('noContradictionsHint') }}</p>
          } @else {
            <div class="space-y-3">
              @for (c of contradictions(); track c.id) {
                <div class="p-3 rounded-lg bg-[#1A1318] border border-[#DC2626]/40 text-xs space-y-1">
                  <div class="flex items-center justify-between">
                    <span class="font-semibold text-[#FCA5A5]">{{ c.title }}</span>
                    <span class="font-meta text-[9px] uppercase text-[#22C55E]">{{ c.confidence }}</span>
                  </div>
                  <p class="text-[#CBD5E1]">{{ c.explanation }}</p>
                </div>
              }
            </div>
          }
        </div>
      </aside>
    </div>
  `,
})
export class TimelineComponent implements OnInit {
  private readonly route = inject(ActivatedRoute);
  private readonly api = inject(ApiService);
  private readonly toast = inject(ToastService);
  readonly i18n = inject(I18nService);

  readonly sessionId = signal('');
  readonly events = signal<TimelineEvent[]>([]);
  readonly contradictions = signal<ContradictionItem[]>([]);
  readonly suspects = signal<SuspectPublic[]>([]);
  readonly evidence = signal<EvidencePublic[]>([]);

  newTime = '';
  newDesc = '';
  newStatus: TimelineEvent['status'] = 'confirmed';

  constructor() {
    effect(() => {
      const _lang = this.i18n.lang();
      if (this.sessionId() && this.contradictions().length && _lang) {
        this.runContradictionScan();
      }
    });
  }

  async ngOnInit(): Promise<void> {
    const sid = this.route.parent?.snapshot.paramMap.get('sessionId') || '';
    this.sessionId.set(sid);
    if (!sid) return;
    const [tl, sus, ev] = await Promise.all([
      this.api.getTimeline(sid),
      this.api.getSuspects(sid),
      this.api.getEvidence(sid),
    ]);
    this.events.set(tl.events);
    this.suspects.set(sus);
    this.evidence.set(ev.filter((i) => i.discovered));
  }

  async addEvent(): Promise<void> {
    if (!this.newTime.trim() || !this.newDesc.trim()) {
      this.toast.warning('Enter both a timestamp and description.');
      return;
    }
    const next: TimelineEvent[] = [
      ...this.events(),
      {
        event_time: this.newTime.trim(),
        event_description: this.newDesc.trim(),
        sort_order: this.events().length,
        suspect_ids: [],
        evidence_references: [],
        status: this.newStatus,
      },
    ];
    this.newTime = '';
    this.newDesc = '';
    await this.persist(next);
  }

  async move(index: number, delta: number): Promise<void> {
    const list = [...this.events()];
    const target = index + delta;
    if (target < 0 || target >= list.length) return;
    [list[index], list[target]] = [list[target], list[index]];
    await this.persist(list);
  }

  async remove(index: number): Promise<void> {
    const list = this.events().filter((_, i) => i !== index);
    await this.persist(list);
  }

  private async persist(list: TimelineEvent[]): Promise<void> {
    const saved = await this.api.saveTimeline(this.sessionId(), list);
    this.events.set(saved.events);
    this.toast.success('Timeline saved.');
  }

  async runContradictionScan(): Promise<void> {
    const found = await this.api.analyzeContradictions(this.sessionId());
    this.contradictions.set(found);
    if (found.length) {
      this.toast.success(`${found.length} contradiction(s) flagged!`);
    } else {
      this.toast.info('No proven contradictions unlocked yet — gather more records and interrogate suspects.');
    }
  }
}
