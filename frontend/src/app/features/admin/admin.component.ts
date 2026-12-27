import { Component, OnInit, inject, signal } from '@angular/core';
import { CommonModule } from '@angular/common';
import { ApiService } from '../../core/services/api.service';

@Component({
  selector: 'mc-admin',
  standalone: true,
  imports: [CommonModule],
  template: `
    <div class="space-y-5">
      <h1 class="font-display text-3xl font-bold">Admin Operations Console</h1>
      @if (error()) {
        <div class="noir-card rounded-xl p-6 border border-[#DC2626]/50 text-sm text-[#FCA5A5]">
          {{ error() }}
        </div>
      } @else if (overview()) {
        <pre class="noir-card rounded-xl p-5 font-meta text-xs overflow-x-auto text-[#CBD5E1]">{{ overview() | json }}</pre>
      } @else {
        <p class="text-sm text-[#94A3B8]">Verifying administrator clearance...</p>
      }
    </div>
  `,
})
export class AdminComponent implements OnInit {
  private readonly api = inject(ApiService);
  readonly overview = signal<Record<string, unknown> | null>(null);
  readonly error = signal('');

  async ngOnInit(): Promise<void> {
    try {
      this.overview.set(await this.api.getAdminOverview());
    } catch {
      this.error.set('403 Forbidden — Server-verified administrator clearance is required for this console.');
    }
  }
}
