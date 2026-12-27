import { Component, OnInit, inject, signal } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { Router } from '@angular/router';
import { AuthService } from '../../core/services/auth.service';
import { ApiService } from '../../core/services/api.service';
import { ToastService } from '../../core/services/toast.service';
import { I18nService, LangCode } from '../../core/services/i18n.service';

@Component({
  selector: 'mc-profile',
  standalone: true,
  imports: [CommonModule, FormsModule],
  template: `
    <div class="max-w-2xl mx-auto space-y-6">
      <h1 class="font-display text-3xl font-bold">{{ i18n.t('identityTitle') }}</h1>

      <div class="noir-card rounded-xl p-6 space-y-4">
        <div>
          <label class="block text-xs text-[#94A3B8] mb-1">{{ i18n.t('displayName') }}</label>
          <input type="text" [(ngModel)]="username" class="noir-input" />
        </div>
        <div>
          <label class="block text-xs text-[#94A3B8] mb-1">{{ i18n.t('preferredLanguage') }}</label>
          <select [(ngModel)]="language" class="noir-input">
            <option value="en">English</option>
            <option value="hi">हिन्दी (Hindi)</option>
            <option value="kn">ಕನ್ನಡ (Kannada)</option>
          </select>
        </div>
        <div>
          <label class="block text-xs text-[#94A3B8] mb-1">{{ i18n.t('experienceLevel') }}</label>
          <select [(ngModel)]="experience" class="noir-input">
            <option value="beginner">Beginner</option>
            <option value="intermediate">Intermediate</option>
            <option value="veteran">Veteran</option>
          </select>
        </div>
        <button type="button" class="btn-gold text-xs" (click)="save()" [disabled]="saving()">
          {{ saving() ? i18n.t('saving') : i18n.t('saveProfile') }}
        </button>
      </div>

      <div class="noir-card rounded-xl p-6 border border-[#DC2626]/40 space-y-3">
        <h2 class="font-display text-lg font-bold text-[#FCA5A5]">{{ i18n.t('dangerZone') }}</h2>
        <p class="text-xs text-[#94A3B8]">{{ i18n.t('dangerZoneDesc') }}</p>
        <button type="button" class="btn-crimson text-xs" (click)="removeAccount()">{{ i18n.t('deleteAccountBtn') }}</button>
      </div>
    </div>
  `,
})
export class ProfileComponent implements OnInit {
  private readonly auth = inject(AuthService);
  private readonly api = inject(ApiService);
  readonly i18n = inject(I18nService);
  private readonly toast = inject(ToastService);
  private readonly router = inject(Router);

  username = '';
  language: LangCode = 'en';
  experience = 'beginner';
  readonly saving = signal(false);

  ngOnInit(): void {
    const u = this.auth.user();
    if (u) {
      this.username = u.username;
      this.language = this.i18n.lang();
      this.experience = u.experience_level || 'beginner';
    }
  }

  async save(): Promise<void> {
    this.saving.set(true);
    try {
      await this.auth.updateProfile({
        username: this.username,
        preferred_language: this.language,
        experience_level: this.experience,
      });
      this.i18n.setLanguage(this.language);
      const sessions = await this.api.listSessions();
      for (const s of sessions.filter((x) => x.status === 'active' || x.status === 'paused')) {
        await this.api.updateSessionLanguage(s.id, this.language);
      }
      this.toast.success(this.i18n.t('saveProfile'));
    } finally {
      this.saving.set(false);
    }
  }

  async removeAccount(): Promise<void> {
    if (!confirm(this.i18n.t('dangerZoneDesc'))) return;
    await this.auth.deleteAccount();
    this.toast.info(this.i18n.t('deleteAccountBtn'));
    await this.router.navigate(['/']);
  }
}
