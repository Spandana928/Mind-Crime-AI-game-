import { Component, OnInit, inject, signal } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormBuilder, ReactiveFormsModule, Validators } from '@angular/forms';
import { ActivatedRoute, Router, RouterLink } from '@angular/router';
import { AuthService } from '../../core/services/auth.service';
import { ToastService } from '../../core/services/toast.service';

@Component({
  selector: 'mc-auth',
  standalone: true,
  imports: [CommonModule, ReactiveFormsModule, RouterLink],
  template: `
    <div class="min-h-screen bg-[#080B12] flex items-center justify-center p-4 relative overflow-hidden">
      <div class="rain-overlay absolute inset-0 opacity-40 pointer-events-none"></div>

      <div class="relative z-10 w-full max-w-md noir-card rounded-xl p-6 sm:p-8 border border-[#D4AF37]/30">
        <div class="text-center mb-6">
          <a routerLink="/" class="font-display text-2xl font-bold tracking-[0.16em]">
            MINDCRIME <span class="text-[#DC2626]">AI</span>
          </a>
          <p class="text-xs text-[#94A3B8] mt-1 font-meta uppercase tracking-widest">
            {{ mode() === 'register' ? 'Create Detective Profile' : mode() === 'forgot' ? 'Reset Credentials' : 'Headquarters Clearance' }}
          </p>
        </div>

        @if (error()) {
          <div class="mb-4 p-3 rounded-md bg-[#DC2626]/15 border border-[#DC2626]/50 text-xs text-[#FCA5A5]">
            {{ error() }}
          </div>
        }

        @if (mode() === 'forgot') {
          <p class="text-xs text-[#94A3B8] leading-relaxed mb-4">
            When Supabase Auth is configured in production, password-reset magic links are dispatched via email.
            For local testing, register a new detective account or enter instantly with Guest Mode.
          </p>
          <a routerLink="/auth/login" class="btn-ghost w-full">Back to Login</a>
        } @else {
          <form [formGroup]="form" (ngSubmit)="submit()" class="space-y-4">
            @if (mode() === 'register') {
              <div>
                <label class="block text-xs text-[#94A3B8] mb-1">Detective Name</label>
                <input type="text" formControlName="username" class="noir-input" placeholder="Inspector Cole" />
              </div>
            }

            <div>
              <label class="block text-xs text-[#94A3B8] mb-1">Email Address</label>
              <input type="email" formControlName="email" class="noir-input" placeholder="detective@agency.test" />
            </div>

            <div>
              <label class="block text-xs text-[#94A3B8] mb-1">Password</label>
              <input type="password" formControlName="password" class="noir-input" placeholder="••••••••" />
            </div>

            <button type="submit" class="btn-crimson w-full" [disabled]="loading()">
              {{ loading() ? 'Authenticating...' : mode() === 'register' ? 'Register Badge' : 'Sign In to HQ' }}
            </button>
          </form>

          <div class="my-5 flex items-center gap-3 text-[11px] text-[#94A3B8]">
            <div class="h-px bg-[#293241] flex-1"></div>
            <span>OR</span>
            <div class="h-px bg-[#293241] flex-1"></div>
          </div>

          <button type="button" class="btn-gold w-full" (click)="enterAsGuest()" [disabled]="loading()">
            🕵️ Enter Instantly as Guest Detective
          </button>

          <div class="mt-5 flex items-center justify-between text-xs text-[#94A3B8]">
            @if (mode() === 'login') {
              <a routerLink="/auth/register" class="hover:text-[#D4AF37]">Create Account</a>
              <a routerLink="/auth/forgot" class="hover:text-white">Forgot password?</a>
            } @else {
              <a routerLink="/auth/login" class="hover:text-[#D4AF37]">Already registered? Sign In</a>
            }
          </div>
        }
      </div>
    </div>
  `,
})
export class AuthComponent implements OnInit {
  private readonly fb = inject(FormBuilder);
  private readonly route = inject(ActivatedRoute);
  private readonly router = inject(Router);
  private readonly auth = inject(AuthService);
  private readonly toast = inject(ToastService);

  readonly mode = signal<'login' | 'register' | 'forgot'>('login');
  readonly loading = signal(false);
  readonly error = signal('');

  readonly form = this.fb.nonNullable.group({
    username: ['Detective'],
    email: ['', [Validators.required, Validators.email]],
    password: ['', [Validators.required, Validators.minLength(6)]],
  });

  ngOnInit(): void {
    this.route.data.subscribe((d) => {
      if (d['mode']) this.mode.set(d['mode']);
    });
  }

  async submit(): Promise<void> {
    if (this.form.invalid) {
      this.error.set('Please enter a valid email and password (min 6 characters).');
      return;
    }
    this.loading.set(true);
    this.error.set('');
    const { email, password, username } = this.form.getRawValue();
    try {
      if (this.mode() === 'register') {
        await this.auth.register(email, password, username);
        this.toast.success('Badge issued! Welcome to MindCrime AI.');
      } else {
        await this.auth.login(email, password);
        this.toast.success('Welcome back, Detective.');
      }
      await this.router.navigate(['/dashboard']);
    } catch (err: unknown) {
      this.error.set((err as { error?: { detail?: string } })?.error?.detail || 'Authentication failed.');
    } finally {
      this.loading.set(false);
    }
  }

  async enterAsGuest(): Promise<void> {
    this.loading.set(true);
    try {
      await this.auth.startGuest('Detective Guest');
      this.toast.success('Guest clearance active. Demo cases ready.');
      await this.router.navigate(['/dashboard']);
    } catch {
      this.error.set('Unable to contact headquarters backend.');
    } finally {
      this.loading.set(false);
    }
  }
}
