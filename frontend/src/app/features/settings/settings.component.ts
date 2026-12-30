import { Component, inject, signal } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { AudioService } from '../../core/services/audio.service';
import { AuthService } from '../../core/services/auth.service';
import { ApiService } from '../../core/services/api.service';
import { getApiBaseUrl, getStoredApiOverride, isValidHttpsApiUrl, setStoredApiOverride } from '../../core/services/api-config';
import { BackendStatusService } from '../../core/services/backend-status.service';
import { ToastService } from '../../core/services/toast.service';
import { I18nService, LangCode } from '../../core/services/i18n.service';

@Component({
  selector: 'mc-settings',
  standalone: true,
  imports: [CommonModule, FormsModule],
  template: `
    <div class="max-w-2xl mx-auto space-y-6">
      <h1 class="font-display text-3xl font-bold">{{ i18n.t('preferencesTitle') }}</h1>

      <div class="noir-card rounded-xl p-6 space-y-5">
        <h2 class="font-meta text-xs uppercase tracking-widest text-[#D4AF37]">{{ i18n.t('audioControls') }}</h2>
        <div class="flex items-center justify-between text-sm">
          <span>{{ i18n.t('muteAll') }}</span>
          <button type="button" class="btn-ghost text-xs" (click)="audio.toggleMute()">
            {{ audio.muted() ? i18n.t('unmute') : i18n.t('mute') }}
          </button>
        </div>
        <div class="flex items-center justify-between text-sm">
          <span>{{ i18n.t('rainAmbience') }}</span>
          <button type="button" class="btn-ghost text-xs" (click)="audio.toggleRain()">
            {{ audio.rainActive() ? i18n.t('stopRain') : i18n.t('startRain') }}
          </button>
        </div>
        <div>
          <label class="text-xs text-[#94A3B8] block mb-1">{{ i18n.t('ambienceVol') }} ({{ Math.round(audio.ambienceVolume() * 100) }}%)</label>
          <input type="range" min="0" max="1" step="0.05" [ngModel]="audio.ambienceVolume()" (ngModelChange)="audio.setAmbienceVolume($event)" class="w-full accent-[#D4AF37]" />
        </div>
      </div>

      <div class="noir-card rounded-xl p-6 space-y-4">
        <h2 class="font-meta text-xs uppercase tracking-widest text-[#D4AF37]">{{ i18n.t('langReadability') }}</h2>
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 text-sm">
          <span>{{ i18n.t('interfaceLanguage') }}</span>
          <select [ngModel]="i18n.lang()" (ngModelChange)="setLang($event)" class="noir-input !w-auto text-xs" [disabled]="savingLang()">
            <option value="en">English</option>
            <option value="hi">हिन्दी (Hindi)</option>
            <option value="kn">ಕನ್ನಡ (Kannada)</option>
          </select>
        </div>
        <p class="text-xs text-[#94A3B8] leading-relaxed">{{ i18n.t('langHint') }}</p>
        @if (savingLang()) {
          <p class="text-xs text-[#D4AF37] font-meta">{{ i18n.t('updatingLanguage') }}</p>
        }
        <div>
          <label class="text-xs text-[#94A3B8] block mb-1">{{ i18n.t('fontScale') }} ({{ Math.round(fontScale() * 100) }}%)</label>
          <input type="range" min="0.9" max="1.25" step="0.05" [ngModel]="fontScale()" (ngModelChange)="updateScale($event)" class="w-full accent-[#38BDF8]" />
        </div>
      </div>

      <!-- Cloud Backend & Offline Mode -->
      <div class="noir-card rounded-xl p-6 space-y-4">
        <div class="flex items-center justify-between gap-2">
          <h2 class="font-meta text-xs uppercase tracking-widest text-[#D4AF37]">Server &amp; Offline Mode</h2>
          <span
            class="px-2 py-0.5 rounded-full text-[10px] font-meta uppercase border"
            [ngClass]="{
              'border-[#22C55E]/50 bg-[#22C55E]/10 text-[#86EFAC]': backendStatus.isOnline(),
              'border-[#F59E0B]/50 bg-[#F59E0B]/10 text-[#FCD34D]': backendStatus.offlineMode() || backendStatus.isConnecting(),
              'border-[#DC2626]/50 bg-[#DC2626]/10 text-[#FCA5A5]': !backendStatus.offlineMode() && !backendStatus.isOnline() && !backendStatus.isConnecting()
            }"
          >
            {{ backendStatus.offlineMode() ? 'Offline Local' : backendStatus.state() }}
          </span>
        </div>

        <p class="text-xs text-[#94A3B8] leading-relaxed">
          Active endpoint:
          <span class="font-meta text-[#E2E8F0]">{{ activeApiUrl() || 'Not configured (Offline Mode available)' }}</span>
          <br />
          Offline Mode uses bundled curated cases, procedural mysteries, and rule-based interrogation (never labelled as live Gemini AI).
        </p>

        <div class="space-y-2">
          <label class="text-xs text-[#94A3B8] block">Custom HTTPS Backend URL (optional)</label>
          <div class="flex flex-col sm:flex-row gap-2">
            <input
              type="url"
              class="noir-input flex-1 text-xs"
              placeholder="https://your-service.onrender.com/api/v1"
              [ngModel]="backendUrlInput()"
              (ngModelChange)="backendUrlInput.set($event)"
            />
            <button type="button" class="btn-gold text-xs whitespace-nowrap" (click)="saveBackendUrl()">Save URL</button>
          </div>
        </div>

        <div class="flex flex-wrap gap-2 pt-1">
          <button type="button" class="btn-ghost text-xs" [disabled]="backendStatus.isConnecting()" (click)="retryBackend()">
            {{ backendStatus.isConnecting() ? 'Connecting…' : 'Test / Retry Connection' }}
          </button>
          <button type="button" class="btn-ghost text-xs" (click)="toggleOffline()">
            {{ backendStatus.offlineMode() ? 'Switch to Online Mode' : 'Switch to Offline Mode' }}
          </button>
        </div>
      </div>
    </div>
  `,
})
export class SettingsComponent {
  readonly audio = inject(AudioService);
  readonly i18n = inject(I18nService);
  readonly backendStatus = inject(BackendStatusService);
  private readonly auth = inject(AuthService);
  private readonly api = inject(ApiService);
  private readonly toast = inject(ToastService);
  readonly Math = Math;
  readonly fontScale = signal(1);
  readonly savingLang = signal(false);
  readonly backendUrlInput = signal(getStoredApiOverride());
  readonly activeApiUrl = signal(getApiBaseUrl());

  async setLang(code: LangCode): Promise<void> {
    this.i18n.setLanguage(code);
    const token = this.i18n.nextToken();
    this.savingLang.set(true);
    try {
      // Persist to authenticated/guest database profile so language survives reloads & logins
      if (this.auth.isAuthenticated()) {
        await this.auth.updateProfile({ preferred_language: code });
        if (!this.i18n.isLatest(token)) return;
        // Also update the active/most recent session language without restarting it
        const sessions = await this.api.listSessions();
        if (!this.i18n.isLatest(token)) return;
        for (const s of sessions.filter((x) => x.status === 'active' || x.status === 'paused')) {
          await this.api.updateSessionLanguage(s.id, code);
        }
      }
      if (this.i18n.isLatest(token)) {
        this.toast.success(
          code === 'hi' ? 'भाषा हिन्दी में बदल दी गई है।' : code === 'kn' ? 'ಭಾಷೆಯನ್ನು ಕನ್ನಡಕ್ಕೆ ಬದಲಾಯಿಸಲಾಗಿದೆ.' : 'Language changed to English.'
        );
      }
    } catch {
      if (this.i18n.isLatest(token)) {
        this.toast.warning(
          code === 'hi' ? 'भाषा सहेजी गई, पर सर्वर से संपर्क नहीं हो सका।' : code === 'kn' ? 'ಭಾಷೆ ಸ್ಥಳೀಯವಾಗಿ ಉಳಿಸಲಾಗಿದೆ.' : 'Language updated locally; could not sync to server.'
        );
      }
    } finally {
      if (this.i18n.isLatest(token)) {
        this.savingLang.set(false);
      }
    }
  }

  saveBackendUrl(): void {
    const raw = this.backendUrlInput().trim();
    if (raw && !isValidHttpsApiUrl(raw)) {
      this.toast.error('Please enter a valid HTTPS URL (starting with https://).');
      return;
    }
    setStoredApiOverride(raw);
    this.activeApiUrl.set(getApiBaseUrl());
    this.toast.success(raw ? 'HTTPS backend URL saved. Testing connection…' : 'Custom URL cleared.');
    if (raw) {
      this.backendStatus.leaveOfflineMode();
      void this.backendStatus.checkConnection(true);
    }
  }

  async retryBackend(): Promise<void> {
    this.backendStatus.leaveOfflineMode();
    const ok = await this.backendStatus.checkConnection(true);
    if (ok) {
      this.toast.success(`Online (${this.backendStatus.aiProvider()}) connected.`);
    } else {
      this.toast.warning('Server unavailable. You can continue playing in Offline Mode.');
    }
  }

  toggleOffline(): void {
    if (this.backendStatus.offlineMode()) {
      this.backendStatus.leaveOfflineMode();
      void this.backendStatus.checkConnection(true);
      this.toast.info('Switched to Online Mode.');
    } else {
      this.auth.startOfflineGuest();
      this.toast.info('Offline Mode enabled — local cases & saved progress active.');
    }
  }

  updateScale(scale: number): void {
    this.fontScale.set(scale);
    document.documentElement.style.setProperty('--mc-font-scale', String(scale));
  }
}
