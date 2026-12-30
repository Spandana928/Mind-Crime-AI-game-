import { Injectable } from '@angular/core';

/**
 * Capacitor-compatible persistent local storage wrapper.
 * Persists across app restarts on Android WebView, iOS, and desktop browsers.
 */
@Injectable({ providedIn: 'root' })
export class OfflineStorageService {
  private readonly prefix = 'mc_offline_v1_';

  read<T>(key: string, fallback: T): T {
    try {
      const raw = localStorage.getItem(this.prefix + key);
      return raw ? (JSON.parse(raw) as T) : fallback;
    } catch {
      return fallback;
    }
  }

  write<T>(key: string, value: T): void {
    try {
      localStorage.setItem(this.prefix + key, JSON.stringify(value));
    } catch {
      // Quota exceeded or storage disabled
    }
  }

  remove(key: string): void {
    try {
      localStorage.removeItem(this.prefix + key);
    } catch {
      // Ignore
    }
  }
}
