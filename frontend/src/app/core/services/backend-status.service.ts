import { Injectable, computed, signal } from '@angular/core';
import { getHealthUrl, isBackendConfigured } from './api-config';

export type BackendState = 'idle' | 'checking' | 'waking' | 'online' | 'offline' | 'unconfigured';

const OFFLINE_PREF_KEY = 'mc_offline_mode_enabled';
const MAX_COLD_START_ATTEMPTS = 3;
const PER_ATTEMPT_TIMEOUT_MS = 12000;

@Injectable({ providedIn: 'root' })
export class BackendStatusService {
  private readonly stateSig = signal<BackendState>('idle');
  private readonly attemptSig = signal<number>(0);
  private readonly errorSig = signal<string>('');
  private readonly aiProviderSig = signal<string>('unknown');
  private readonly offlineModeSig = signal<boolean>(this.readOfflinePref());
  private readonly dismissedBannerSig = signal<boolean>(false);
  private activeProbe: Promise<boolean> | null = null;

  readonly state = this.stateSig.asReadonly();
  readonly attempt = this.attemptSig.asReadonly();
  readonly maxAttempts = MAX_COLD_START_ATTEMPTS;
  readonly lastError = this.errorSig.asReadonly();
  readonly aiProvider = this.aiProviderSig.asReadonly();
  readonly offlineMode = this.offlineModeSig.asReadonly();
  readonly bannerDismissed = this.dismissedBannerSig.asReadonly();

  readonly isOnline = computed(() => this.stateSig() === 'online' && !this.offlineModeSig());
  readonly isConnecting = computed(() => this.stateSig() === 'checking' || this.stateSig() === 'waking');
  readonly showStatusOverlay = computed(() => {
    if (this.offlineModeSig() || this.dismissedBannerSig()) return false;
    const s = this.stateSig();
    return s === 'waking' || s === 'offline' || s === 'unconfigured';
  });

  constructor() {
    if (!isBackendConfigured()) {
      this.stateSig.set('unconfigured');
      this.errorSig.set('No remote HTTPS backend URL is configured in this build yet.');
    } else {
      // Single bounded startup probe — no artificial keep-alive/polling loops.
      void this.checkConnection(false);
    }
  }

  private readOfflinePref(): boolean {
    try {
      return localStorage.getItem(OFFLINE_PREF_KEY) === '1';
    } catch {
      return false;
    }
  }

  enterOfflineMode(): void {
    this.offlineModeSig.set(true);
    this.dismissedBannerSig.set(false);
    try {
      localStorage.setItem(OFFLINE_PREF_KEY, '1');
    } catch {
      // Ignore
    }
  }

  leaveOfflineMode(): void {
    this.offlineModeSig.set(false);
    this.dismissedBannerSig.set(false);
    try {
      localStorage.removeItem(OFFLINE_PREF_KEY);
    } catch {
      // Ignore
    }
  }

  dismissBanner(): void {
    this.dismissedBannerSig.set(true);
  }

  async checkConnection(manual = false): Promise<boolean> {
    if (manual) {
      this.dismissedBannerSig.set(false);
    }
    if (this.activeProbe) return this.activeProbe;

    const healthUrl = getHealthUrl();
    if (!healthUrl) {
      this.stateSig.set('unconfigured');
      this.attemptSig.set(0);
      this.errorSig.set('Remote HTTPS backend URL is not configured yet. You can play full Offline Mode right now.');
      return false;
    }

    this.activeProbe = this.runBoundedProbe(healthUrl).finally(() => {
      this.activeProbe = null;
    });
    return this.activeProbe;
  }

  private async runBoundedProbe(healthUrl: string): Promise<boolean> {
    this.errorSig.set('');
    for (let attempt = 1; attempt <= MAX_COLD_START_ATTEMPTS; attempt++) {
      this.attemptSig.set(attempt);
      this.stateSig.set(attempt === 1 ? 'checking' : 'waking');

      const controller = new AbortController();
      const timer = setTimeout(() => controller.abort(), PER_ATTEMPT_TIMEOUT_MS);
      try {
        const res = await fetch(healthUrl, {
          method: 'GET',
          signal: controller.signal,
          cache: 'no-store',
        });
        clearTimeout(timer);
        if (res.ok) {
          const data = (await res.json().catch(() => ({}))) as { ai_provider?: string };
          this.aiProviderSig.set(data.ai_provider || 'online');
          this.stateSig.set('online');
          this.errorSig.set('');
          return true;
        }
        this.errorSig.set(`Headquarters responded with HTTP ${res.status}.`);
      } catch (err) {
        clearTimeout(timer);
        const aborted = err instanceof Error && err.name === 'AbortError';
        this.errorSig.set(
          aborted
            ? 'Server is still waking up from free-tier sleep.'
            : 'Unable to reach the MindCrime AI backend server.'
        );
      }

      if (attempt < MAX_COLD_START_ATTEMPTS) {
        await new Promise((r) => setTimeout(r, attempt * 2000));
      }
    }

    this.stateSig.set('offline');
    return false;
  }
}
