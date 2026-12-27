import { HttpInterceptorFn } from '@angular/common/http';
import { inject } from '@angular/core';
import { AuthService } from '../services/auth.service';
import { I18nService } from '../services/i18n.service';

export const authInterceptor: HttpInterceptorFn = (req, next) => {
  const auth = inject(AuthService);
  const i18n = inject(I18nService);
  if (req.url.includes('/api/')) {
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
