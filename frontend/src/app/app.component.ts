import { Component, inject } from '@angular/core';
import { RouterOutlet } from '@angular/router';
import { CommonModule } from '@angular/common';
import { ToastService } from './core/services/toast.service';

@Component({
  selector: 'mc-root',
  standalone: true,
  imports: [CommonModule, RouterOutlet],
  template: `
    <router-outlet></router-outlet>

    <!-- Global notification toasts -->
    <div class="fixed bottom-5 right-5 z-[1000] flex flex-col gap-2.5 max-w-sm w-full pointer-events-none px-3">
      @for (toast of toastService.toasts(); track toast.id) {
        <div
          class="pointer-events-auto noir-card rounded-lg px-4 py-3 text-sm flex items-start justify-between gap-3 border-l-4 transition-all"
          [ngClass]="{
            'border-l-[#22C55E]': toast.type === 'success',
            'border-l-[#DC2626]': toast.type === 'error',
            'border-l-[#F59E0B]': toast.type === 'warning',
            'border-l-[#38BDF8]': toast.type === 'info'
          }"
          role="status"
          aria-live="polite"
        >
          <span class="text-[#F8FAFC] leading-snug">{{ toast.message }}</span>
          <button
            type="button"
            class="text-[#94A3B8] hover:text-white text-xs leading-none"
            (click)="toastService.dismiss(toast.id)"
            aria-label="Dismiss notification"
          >✕</button>
        </div>
      }
    </div>
  `,
})
export class AppComponent {
  readonly toastService = inject(ToastService);
}
