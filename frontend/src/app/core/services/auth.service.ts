import { Injectable, computed, inject, signal } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { firstValueFrom } from 'rxjs';
import { environment } from '../../../environments/environment';
import { AuthResponse, User } from '../models/game.models';
import { I18nService } from './i18n.service';

const TOKEN_KEY = 'mc_access_token';
const USER_KEY = 'mc_user';

@Injectable({ providedIn: 'root' })
export class AuthService {
  private readonly http = inject(HttpClient);
  private readonly i18n = inject(I18nService);
  private readonly tokenSig = signal<string | null>(this.readStorage(TOKEN_KEY));
  private readonly userSig = signal<User | null>(this.readUser());

  readonly token = this.tokenSig.asReadonly();
  readonly user = this.userSig.asReadonly();
  readonly isAuthenticated = computed(() => !!this.tokenSig());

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

  async startGuest(username = 'Detective Guest', preferred_language?: string): Promise<User> {
    const lang = preferred_language || this.i18n.lang();
    const res = await firstValueFrom(
      this.http.post<AuthResponse>(`${environment.apiUrl}/auth/guest`, { username, preferred_language: lang })
    );
    this.persist(res);
    return res.user;
  }

  async ensureSession(): Promise<User> {
    const existing = this.userSig();
    if (this.tokenSig() && existing) {
      return existing;
    }
    return this.startGuest();
  }

  async register(email: string, password: string, username: string, preferred_language = 'en'): Promise<User> {
    const res = await firstValueFrom(
      this.http.post<AuthResponse>(`${environment.apiUrl}/auth/register`, {
        email,
        password,
        username,
        preferred_language,
      })
    );
    this.persist(res);
    return res.user;
  }

  async login(email: string, password: string): Promise<User> {
    const res = await firstValueFrom(
      this.http.post<AuthResponse>(`${environment.apiUrl}/auth/login`, { email, password })
    );
    this.persist(res);
    return res.user;
  }

  async refreshMe(): Promise<User | null> {
    if (!this.tokenSig()) return null;
    try {
      const user = await firstValueFrom(this.http.get<User>(`${environment.apiUrl}/users/me`));
      this.userSig.set(user);
      localStorage.setItem(USER_KEY, JSON.stringify(user));
      return user;
    } catch {
      this.logout();
      return null;
    }
  }

  async updateProfile(patch: Partial<User>): Promise<User> {
    const user = await firstValueFrom(this.http.patch<User>(`${environment.apiUrl}/users/me`, patch));
    this.userSig.set(user);
    localStorage.setItem(USER_KEY, JSON.stringify(user));
    return user;
  }

  async deleteAccount(): Promise<void> {
    await firstValueFrom(this.http.delete(`${environment.apiUrl}/users/me`));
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
