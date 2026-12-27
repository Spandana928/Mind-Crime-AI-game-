import { Component, OnInit, inject, signal } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { ActivatedRoute } from '@angular/router';
import { ApiService } from '../../core/services/api.service';
import { ToastService } from '../../core/services/toast.service';
import { I18nService } from '../../core/services/i18n.service';
import { NoteItem } from '../../core/models/game.models';

@Component({
  selector: 'mc-detective-notebook',
  standalone: true,
  imports: [CommonModule, FormsModule],
  template: `
    <div class="space-y-4">
      <div class="flex flex-wrap items-center justify-between gap-3">
        <div>
          <h2 class="font-display text-2xl font-bold">{{ i18n.t('notebookTitle') }}</h2>
          <p class="text-xs text-[#94A3B8]">{{ i18n.t('notebookDesc') }}</p>
        </div>
        <div class="flex gap-2">
          <button type="button" class="btn-ghost text-xs" (click)="exportNotes()">{{ i18n.t('exportMd') }}</button>
          <button type="button" class="btn-crimson text-xs" (click)="addNote()">{{ i18n.t('newNoteBtn') }}</button>
        </div>
      </div>

      <div class="grid md:grid-cols-2 gap-4">
        @if (notes().length === 0) {
          <div class="md:col-span-2 noir-card rounded-xl p-10 text-center text-sm text-[#94A3B8] border border-dashed border-[#293241]">
            {{ i18n.t('emptyNotes') }}
          </div>
        }
        @for (n of notes(); track $index) {
          <article class="noir-card rounded-xl p-4 space-y-3 border" [ngClass]="n.is_pinned ? 'border-[#D4AF37]/60' : 'border-[#293241]'">
            <div class="flex items-center gap-2">
              <input type="text" [(ngModel)]="n.title" class="noir-input !py-1.5 text-sm font-semibold flex-1" [placeholder]="i18n.t('noteTitlePlaceholder')" />
              <button type="button" class="btn-ghost !px-2.5 !py-1.5 text-xs" (click)="n.is_pinned = !n.is_pinned; save()">
                {{ n.is_pinned ? '📌' : i18n.t('pinBtn') }}
              </button>
              <button type="button" class="btn-ghost !px-2.5 !py-1.5 text-xs text-[#FCA5A5]" (click)="remove($index)">✕</button>
            </div>
            <textarea
              [(ngModel)]="n.content"
              rows="5"
              class="noir-input font-doc text-xs leading-relaxed"
              [placeholder]="i18n.t('noteBodyPlaceholder')"
            ></textarea>
            <div class="flex items-center justify-between">
              <select [(ngModel)]="n.category" class="noir-input !w-auto !py-1 text-xs">
                <option value="general">{{ i18n.t('note_general') }}</option>
                <option value="theory">{{ i18n.t('note_theory') }}</option>
                <option value="alibi">{{ i18n.t('note_alibi') }}</option>
                <option value="evidence">{{ i18n.t('note_evidence') }}</option>
              </select>
              <button type="button" class="btn-gold !py-1 !px-3 text-xs" (click)="save()">{{ i18n.t('save') }}</button>
            </div>
          </article>
        }
      </div>
    </div>
  `,
})
export class DetectiveNotebookComponent implements OnInit {
  private readonly route = inject(ActivatedRoute);
  private readonly api = inject(ApiService);
  private readonly toast = inject(ToastService);
  readonly i18n = inject(I18nService);

  readonly sessionId = signal('');
  readonly notes = signal<NoteItem[]>([]);

  async ngOnInit(): Promise<void> {
    const sid = this.route.parent?.snapshot.paramMap.get('sessionId') || '';
    this.sessionId.set(sid);
    if (!sid) return;
    const res = await this.api.getNotes(sid);
    this.notes.set(res.notes);
  }

  addNote(): void {
    this.notes.update((list) => [
      {
        title: this.i18n.t('noteTitlePlaceholder'),
        category: 'theory',
        content: '',
        linked_evidence_ids: [],
        linked_suspect_ids: [],
        is_pinned: false,
      },
      ...list,
    ]);
  }

  async remove(index: number): Promise<void> {
    this.notes.update((list) => list.filter((_, i) => i !== index));
    await this.save();
  }

  async save(): Promise<void> {
    const res = await this.api.saveNotes(this.sessionId(), this.notes());
    this.notes.set(res.notes);
    this.toast.success(this.i18n.t('save'));
  }

  exportNotes(): void {
    const md = this.notes()
      .map((n) => `## ${n.title} (${n.category})\n\n${n.content}\n`)
      .join('\n---\n\n');
    const blob = new Blob([md], { type: 'text/markdown' });
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = `mindcrime-notes-${this.sessionId()}.md`;
    a.click();
  }
}
