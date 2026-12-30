import { environment } from '../../../environments/environment';

const OVERRIDE_KEY = 'mc_backend_api_override';

export function isValidHttpsApiUrl(url: string): boolean {
  const trimmed = (url || '').trim();
  if (!trimmed) return false;
  try {
    const parsed = new URL(trimmed);
    return parsed.protocol === 'https:';
  } catch {
    return false;
  }
}

export function normalizeApiUrl(raw: string): string {
  const cleaned = (raw || '').trim().replace(/\/+$/, '');
  if (!cleaned) return '';
  if (cleaned.endsWith('/api/v1')) return cleaned;
  return `${cleaned}/api/v1`;
}

export function getStoredApiOverride(): string {
  try {
    const raw = localStorage.getItem(OVERRIDE_KEY) || '';
    if (isValidHttpsApiUrl(raw)) return normalizeApiUrl(raw);
  } catch {
    // Storage unavailable
  }
  return '';
}

export function setStoredApiOverride(rawUrl: string): boolean {
  const cleaned = (rawUrl || '').trim();
  try {
    if (!cleaned) {
      localStorage.removeItem(OVERRIDE_KEY);
      return true;
    }
    const normalized = normalizeApiUrl(cleaned);
    if (!isValidHttpsApiUrl(normalized)) return false;
    localStorage.setItem(OVERRIDE_KEY, normalized);
    return true;
  } catch {
    return false;
  }
}

/**
 * Resolve the active API base URL.
 * - In local dev (`environment.production === false`), defaults to `/api/v1` (Angular proxy).
 * - In production APK/web, uses `PROD_API_OVERRIDE` (HTTPS-only) or `environment.apiUrl`.
 * - Returns `''` when no remote HTTPS backend is configured yet so the app cleanly offers Offline Mode.
 */
export function getApiBaseUrl(): string {
  const override = getStoredApiOverride();
  if (override) return override;
  const envUrl = (environment.apiUrl || '').trim().replace(/\/+$/, '');
  if (!envUrl) return '';
  if (!environment.production) return envUrl;
  // In production, only permit HTTPS URLs or relative web paths (never localhost / LAN HTTP in APK).
  if (envUrl.startsWith('https://')) return envUrl;
  const isCapacitorNative =
    typeof window !== 'undefined' &&
    Boolean((window as unknown as { Capacitor?: { isNativePlatform?: () => boolean } }).Capacitor?.isNativePlatform?.());
  if (envUrl.startsWith('/') && !isCapacitorNative) return envUrl;
  return '';
}

export function getHealthUrl(): string {
  const api = getApiBaseUrl();
  if (!api) return '';
  return `${api.replace(/\/api\/v1$/, '')}/health`;
}

export function isBackendConfigured(): boolean {
  return Boolean(getApiBaseUrl());
}
