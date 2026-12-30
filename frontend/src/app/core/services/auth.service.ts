import { Injectable, computed, inject, signal } from '@angular/core';
import { HttpClient, HttpErrorResponse } from '@angular/common/http';
import { firstValueFrom } from 'rxjs';
import { AuthResponse, User } from '../models/game.models';
import { getApiBaseUrl } from './api-config';
import { BackendStatusService } from './backend-status.service';
import { I18nService } from './i18n.service';

const TOKEN_KEY = 'mc_access_token';
const USER_KEY = 'mc_user';

@Injectable({ providedIn: 'root' })
export class AuthService {
  private readonly http = inject(HttpClient);
  private readonly i18n = inject(I18nService);
  private readonly backendStatus = inject(BackendStatusService);
  private readonly tokenSig = signal<string | null>(this.readStorage(TOKEN_KEY));
  private readonly userSig = signal<User | null>(this.readUser());

  readonly token = this.tokenSig.asReadonly();
  readonly user = this.userSig.asReadonly();
  readonly isAuthenticated = computed(() => Boolean(this.tokenSig() || this.userSig()?.id === 'offline_guest'));
  readonly isOfflineGuest = computed(() => this.userSig()?.id === 'offline_guest');

  private readStorage(key: string): string | null {
    try {
      return localStorage.getItem(key);
    } catch {
      return null;
    }
  }

  private readUser(): User | null {
    try {
      const raw = localStorage.getItem(USER_KEY);
      return raw ? (JSON.parse(raw) as User) : null;
    } catch {
      return null;
    }
  }

  private apiBase(): string {
    const base = getApiBaseUrl();
    if (!base) {
      throw new Error('Backend server URL is not configured yet. Continue in Offline Mode or set your HTTPS server URL in Settings.');
    }
    return base;
  }

  private persist(res: AuthResponse): void {
    this.tokenSig.set(res.access_token);
    this.userSig.set(res.user);
    this.i18n.syncFromProfile(res.user.preferred_language);
    try {
      localStorage.setItem(TOKEN_KEY, res.access_token);
      localStorage.setItem(USER_KEY, JSON.stringify(res.user));
    } catch {
      // Storage unavailable
    }
  }

  startOfflineGuest(username = 'Offline Detective'): User {
    this.backendStatus.enterOfflineMode();
    const guest: User = {
      id: 'offline_guest',
      email: null,
      username,
      avatar_url: 'michael-carter',
      role: 'player',
      is_guest: true,
      email_verified: false,
      detective_rank: 'Junior Detective',
      total_xp: 0,
      preferred_language: this.i18n.lang(),
      preferred_mode: 'murder_mystery',
      experience_level: 'beginner',
      onboarding_completed: true,
      created_at: new Date().toISOString(),
    };
    this.tokenSig.set(null);
    this.userSig.set(guest);
    try {
      localStorage.removeItem(TOKEN_KEY);
      localStorage.setItem(USER_KEY, JSON.stringify(guest));
    } catch {
      // Ignore
    }
    return guest;
  }

  async startGuest(username = 'Detective Guest', preferred_language?: string): Promise<User> {
    if (this.backendStatus.offlineMode() || !getApiBaseUrl()) {
      return this.startOfflineGuest(username);
    }
    const lang = preferred_language || this.i18n.lang();
    try {
      const res = await firstValueFrom(
        this.http.post<AuthResponse>(`${this.apiBase()}/auth/guest`, { username, preferred_language: lang })
      );
      this.backendStatus.leaveOfflineMode();
      this.persist(res);
      return res.user;
    } catch {
      // Seamless fallback to persistent offline guest mode when server is unreachable
      return this.startOfflineGuest(username);
    }
  }

  async ensureSession(): Promise<User> {
    const existing = this.userSig();
    if ((this.tokenSig() || existing?.id === 'offline_guest') && existing) {
      return existing;
    }
    return this.startGuest();
  }

  async register(email: string, password: string, username: string, preferred_language = 'en'): Promise<User> {
    const res = await firstValueFrom(
      this.http.post<AuthResponse>(`${this.apiBase()}/auth/register`, {
        email,
        password,
        username,
        preferred_language,
      })
    );
    this.backendStatus.leaveOfflineMode();
    this.persist(res);
    return res.user;
  }

  async login(email: string, password: string): Promise<User> {
    const res = await firstValueFrom(
      this.http.post<AuthResponse>(`${this.apiBase()}/auth/login`, { email, password })
    );
    this.backendStatus.leaveOfflineMode();
    this.persist(res);
    return res.user;
  }

  async refreshMe(): Promise<User | null> {
    if (this.isOfflineGuest()) return this.userSig();
    if (!this.tokenSig() || !getApiBaseUrl()) return this.userSig();
    try {
      const user = await firstValueFrom(this.http.get<User>(`${this.apiBase()}/users/me`));
      this.userSig.set(user);
      localStorage.setItem(USER_KEY, JSON.stringify(user));
      return user;
    } catch (err) {
      // Only log out on explicit 401; preserve session through Render cold-start / network drops.
      if (err instanceof HttpErrorResponse && err.status === 401) {
        this.logout();
        return null;
      }
      return this.userSig();
    }
  }

  async updateProfile(patch: Partial<User>): Promise<User> {
    if (this.isOfflineGuest() || !getApiBaseUrl()) {
      const current = this.userSig() || this.startOfflineGuest();
      const updated = { ...current, ...patch };
      this.userSig.set(updated);
      try {
        localStorage.setItem(USER_KEY, JSON.stringify(updated));
      } catch {
        // Ignore
      }
      return updated;
    }
    const user = await firstValueFrom(this.http.patch<User>(`${this.apiBase()}/users/me`, patch));
    this.userSig.set(user);
    localStorage.setItem(USER_KEY, JSON.stringify(user));
    return user;
  }

  async deleteAccount(): Promise<void> {
    if (!this.isOfflineGuest() && getApiBaseUrl()) {
      await firstValueFrom(this.http.delete(`${this.apiBase()}/users/me`));
    }
    this.logout();
  }

  logout(): void {
    this.tokenSig.set(null);
    this.userSig.set(null);
    try {
      localStorage.removeItem(TOKEN_KEY);
      localStorage.removeItem(USER_KEY);
    } catch {
      // Ignore
    }
  }
}
