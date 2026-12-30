import { Component, inject, signal } from '@angular/core';
import { CommonModule } from '@angular/common';
import { Router, RouterLink, RouterLinkActive, RouterOutlet } from '@angular/router';
import { AuthService } from '../core/services/auth.service';
import { AudioService } from '../core/services/audio.service';
import { BackendStatusService } from '../core/services/backend-status.service';
import { I18nService } from '../core/services/i18n.service';

@Component({
  selector: 'mc-app-shell',
  standalone: true,
  imports: [CommonModule, RouterOutlet, RouterLink, RouterLinkActive],
  template: `
    <div class="min-h-screen flex flex-col bg-[#080B12]">
      <!-- Persistent HQ Top Bar -->
      <header class="sticky top-0 z-40 noir-glass border-b border-[#293241]">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 h-16 flex items-center justify-between gap-3">
          <a routerLink="/" class="flex items-center gap-2.5 group shrink-0 whitespace-nowrap">
            <div class="w-8 h-8 rounded-md border border-[#D4AF37]/50 bg-[#171D29] flex items-center justify-center text-[#DC2626] font-display font-bold text-sm shrink-0">
              MC
            </div>
            <span class="font-display font-bold tracking-[0.14em] text-[#F8FAFC] text-base sm:text-lg whitespace-nowrap group-hover:text-[#D4AF37] transition-colors">
              MINDCRIME <span class="text-[#DC2626]">AI</span>
            </span>
          </a>

          <nav class="hidden lg:flex items-center gap-1 text-sm whitespace-nowrap">
            <a routerLink="/dashboard" routerLinkActive="text-[#D4AF37] bg-[#171D29]" class="px-3 py-1.5 rounded-md text-[#94A3B8] hover:text-white transition-colors">{{ i18n.t('dashboard') }}</a>
            <a routerLink="/cases" routerLinkActive="text-[#D4AF37] bg-[#171D29]" class="px-3 py-1.5 rounded-md text-[#94A3B8] hover:text-white transition-colors">{{ i18n.t('cases') }}</a>
            <a routerLink="/leaderboard" routerLinkActive="text-[#D4AF37] bg-[#171D29]" class="px-3 py-1.5 rounded-md text-[#94A3B8] hover:text-white transition-colors">{{ i18n.t('leaderboard') }}</a>
            <a routerLink="/achievements" routerLinkActive="text-[#D4AF37] bg-[#171D29]" class="px-3 py-1.5 rounded-md text-[#94A3B8] hover:text-white transition-colors">{{ i18n.t('achievements') }}</a>
            <a routerLink="/settings" routerLinkActive="text-[#D4AF37] bg-[#171D29]" class="px-3 py-1.5 rounded-md text-[#94A3B8] hover:text-white transition-colors">{{ i18n.t('settings') }}</a>
          </nav>

          <div class="flex items-center gap-2 shrink-0">
            @if (backendStatus.offlineMode() || auth.isOfflineGuest()) {
              <a
                routerLink="/settings"
                class="hidden sm:inline-flex items-center gap-1.5 px-2.5 py-1 rounded-full text-[10px] font-meta uppercase tracking-wider border border-[#F59E0B]/40 bg-[#F59E0B]/10 text-[#FCD34D] whitespace-nowrap"
                title="Playing locally using curated cases & rule-based interrogation"
              >
                <span class="w-1.5 h-1.5 rounded-full bg-[#F59E0B]"></span>
                Offline
              </a>
            }
            <button
              type="button"
              class="btn-ghost !px-2.5 !py-1.5 text-xs whitespace-nowrap"
              (click)="audio.toggleRain()"
              [attr.aria-label]="audio.rainActive() ? 'Stop rain ambience' : 'Play rain ambience'"
              title="Rain Ambience"
            >
              {{ audio.rainActive() ? '🌧 On' : '🌧' }}
            </button>

            @if (auth.user(); as user) {
              <a routerLink="/profile" class="hidden sm:flex items-center gap-2 px-2.5 py-1 rounded-md border border-[#293241] bg-[#171D29] hover:border-[#D4AF37]/50 transition-colors whitespace-nowrap">
                <span class="w-6 h-6 rounded-full bg-[#DC2626]/20 border border-[#DC2626]/50 flex items-center justify-center text-xs font-bold text-[#FCA5A5] shrink-0">
                  {{ user.username.slice(0, 1).toUpperCase() }}
                </span>
                <span class="text-xs font-medium text-[#F8FAFC] max-w-[100px] truncate">{{ user.username }}</span>
                <span class="text-[10px] font-meta text-[#D4AF37]">{{ user.total_xp }} XP</span>
              </a>
              <button type="button" class="btn-ghost !px-3 !py-1.5 text-xs hidden sm:inline-flex whitespace-nowrap" (click)="logout()">{{ i18n.t('exit') }}</button>
            } @else {
              <a routerLink="/auth/login" class="btn-crimson !py-1.5 !px-3.5 text-xs whitespace-nowrap">{{ i18n.t('signIn') }}</a>
            }

            <button
              type="button"
              class="lg:hidden btn-ghost !p-2"
              (click)="mobileOpen.set(!mobileOpen())"
              aria-label="Toggle navigation menu"
            >☰</button>
          </div>
        </div>

        @if (mobileOpen()) {
          <nav class="lg:hidden border-t border-[#293241] bg-[#10151F] px-4 py-3 flex flex-col gap-1.5 text-sm">
            <a routerLink="/dashboard" (click)="mobileOpen.set(false)" class="py-2 text-[#F8FAFC]">{{ i18n.t('dashboard') }}</a>
            <a routerLink="/cases" (click)="mobileOpen.set(false)" class="py-2 text-[#F8FAFC]">{{ i18n.t('cases') }}</a>
            <a routerLink="/leaderboard" (click)="mobileOpen.set(false)" class="py-2 text-[#F8FAFC]">{{ i18n.t('leaderboard') }}</a>
            <a routerLink="/achievements" (click)="mobileOpen.set(false)" class="py-2 text-[#F8FAFC]">{{ i18n.t('achievements') }}</a>
            <a routerLink="/profile" (click)="mobileOpen.set(false)" class="py-2 text-[#F8FAFC]">{{ i18n.t('profile') }}</a>
            <a routerLink="/settings" (click)="mobileOpen.set(false)" class="py-2 text-[#F8FAFC]">{{ i18n.t('settings') }}</a>
          </nav>
        }
      </header>

      <main class="flex-1 w-full max-w-7xl mx-auto px-4 sm:px-6 py-6 sm:py-8">
        <router-outlet></router-outlet>
      </main>
    </div>
  `,
})
export class AppShellComponent {
  readonly auth = inject(AuthService);
  readonly audio = inject(AudioService);
  readonly backendStatus = inject(BackendStatusService);
  readonly i18n = inject(I18nService);
  private readonly router = inject(Router);
  readonly mobileOpen = signal(false);

  logout(): void {
    this.auth.logout();
    this.router.navigate(['/']);
  }
}
