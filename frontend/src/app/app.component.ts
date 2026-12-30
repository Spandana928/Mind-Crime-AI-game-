import { Component, inject } from '@angular/core';
import { Router, RouterOutlet } from '@angular/router';
import { CommonModule } from '@angular/common';
import { AuthService } from './core/services/auth.service';
import { BackendStatusService } from './core/services/backend-status.service';
import { ToastService } from './core/services/toast.service';

@Component({
  selector: 'mc-root',
  standalone: true,
  imports: [CommonModule, RouterOutlet],
  template: `
    <router-outlet></router-outlet>

    <!-- Cold-start / unreachable backend banner (never blocks UI with a blank screen) -->
    @if (backendStatus.showStatusOverlay()) {
      <div
        class="fixed bottom-4 left-4 right-4 sm:right-auto sm:max-w-md z-[950] noir-card rounded-xl border border-[#D4AF37]/40 bg-[#10151F]/95 backdrop-blur-md p-4 shadow-2xl"
        role="status"
        aria-live="polite"
      >
        <div class="flex items-start justify-between gap-3">
          <div class="min-w-0">
            <div class="flex items-center gap-2 text-xs font-meta uppercase tracking-wider text-[#D4AF37]">
              @if (backendStatus.state() === 'waking' || backendStatus.state() === 'checking') {
                <span class="w-2 h-2 rounded-full bg-[#F59E0B] animate-pulse"></span>
                <span>Connecting to HQ ({{ backendStatus.attempt() }}/{{ backendStatus.maxAttempts }})</span>
              } @else if (backendStatus.state() === 'unconfigured') {
                <span class="w-2 h-2 rounded-full bg-[#38BDF8]"></span>
                <span>Offline Ready</span>
              } @else {
                <span class="w-2 h-2 rounded-full bg-[#DC2626]"></span>
                <span>Server Unavailable</span>
              }
            </div>
            <p class="mt-1.5 text-xs text-[#CBD5E1] leading-relaxed">
              @if (backendStatus.state() === 'waking') {
                Free cloud hosting may take 20–50 seconds to wake up. You can wait or play Offline Mode right now.
              } @else if (backendStatus.state() === 'unconfigured') {
                No remote HTTPS backend URL is configured yet. Play curated &amp; procedural mysteries offline or add your server URL in Settings.
              } @else {
                {{ backendStatus.lastError() || 'Unable to reach headquarters right now.' }} Your saved progress is safe.
              }
            </p>
            <div class="mt-3 flex flex-wrap gap-2">
              @if (backendStatus.state() !== 'unconfigured') {
                <button
                  type="button"
                  class="btn-ghost !py-1.5 !px-3 text-xs"
                  [disabled]="backendStatus.isConnecting()"
                  (click)="retryConnection()"
                >
                  {{ backendStatus.isConnecting() ? 'Checking…' : 'Retry' }}
                </button>
              }
              <button
                type="button"
                class="btn-crimson !py-1.5 !px-3 text-xs"
                (click)="playOffline()"
              >
                Play Offline
              </button>
              <button
                type="button"
                class="text-[11px] text-[#94A3B8] hover:text-white px-2 py-1"
                (click)="backendStatus.dismissBanner()"
              >
                Hide
              </button>
            </div>
          </div>
        </div>
      </div>
    }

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
  readonly backendStatus = inject(BackendStatusService);
  private readonly auth = inject(AuthService);
  private readonly router = inject(Router);

  async retryConnection(): Promise<void> {
    const ok = await this.backendStatus.checkConnection(true);
    if (ok) {
      this.toastService.show('Connected to MindCrime AI headquarters.', 'success');
    }
  }

  playOffline(): void {
    this.auth.startOfflineGuest();
    this.toastService.show('Offline Mode enabled — curated cases and rule-based interrogation ready.', 'info');
    this.router.navigate(['/cases']);
  }
}
