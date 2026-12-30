import { HttpInterceptorFn } from '@angular/common/http';
import { inject } from '@angular/core';
import { getApiBaseUrl } from '../services/api-config';
import { AuthService } from '../services/auth.service';
import { I18nService } from '../services/i18n.service';

export const authInterceptor: HttpInterceptorFn = (req, next) => {
  const auth = inject(AuthService);
  const i18n = inject(I18nService);
  const apiBase = getApiBaseUrl();
  const isApiCall = req.url.includes('/api/') || (Boolean(apiBase) && req.url.startsWith(apiBase));

  if (isApiCall) {
    const token = auth.token();
    const headers: Record<string, string> = {
      'Accept-Language': i18n.lang(),
    };
    if (token) {
      headers['Authorization'] = `Bearer ${token}`;
    }
    return next(req.clone({ setHeaders: headers }));
  }
  return next(req);
};
