import { AfterViewInit, Component, ElementRef, inject, signal } from '@angular/core';
import { CommonModule } from '@angular/common';
import { Router, RouterLink } from '@angular/router';
import { gsap } from 'gsap';
import { AuthService } from '../../core/services/auth.service';
import { ApiService } from '../../core/services/api.service';
import { AudioService } from '../../core/services/audio.service';
import { ToastService } from '../../core/services/toast.service';
import { I18nService } from '../../core/services/i18n.service';

@Component({
  selector: 'mc-landing',
  standalone: true,
  imports: [CommonModule, RouterLink],
  template: `
    <div class="min-h-screen bg-[#080B12] text-[#F8FAFC] relative overflow-x-hidden">
      <!-- Navigation -->
      <header class="sticky top-0 z-50 noir-glass border-b border-[#293241]/80">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 h-16 flex items-center justify-between">
          <a routerLink="/" class="flex items-center gap-2.5">
            <div class="w-8 h-8 rounded border border-[#D4AF37]/60 bg-[#171D29] flex items-center justify-center font-display font-bold text-[#DC2626] text-sm">
              MC
            </div>
            <span class="font-display font-bold tracking-[0.16em] text-base sm:text-lg">
              MINDCRIME <span class="text-[#DC2626]">AI</span>
            </span>
          </a>

          <nav class="hidden lg:flex items-center gap-6 text-sm text-[#94A3B8]">
            <a href="#modes" class="hover:text-white transition-colors">{{ i18n.t('gameModesNav') }}</a>
            <a href="#how-it-works" class="hover:text-white transition-colors">{{ i18n.t('howToPlayNav') }}</a>
            <a href="#difficulty" class="hover:text-white transition-colors">{{ i18n.t('difficultyNav') }}</a>
            <a routerLink="/leaderboard" class="hover:text-white transition-colors">{{ i18n.t('leaderboard') }}</a>
            <a href="#faq" class="hover:text-white transition-colors">{{ i18n.t('faqNav') }}</a>
          </nav>

          <div class="flex items-center gap-2.5">
            <a routerLink="/settings" class="btn-ghost !py-1.5 !px-2.5 text-xs" [title]="i18n.t('settings')">🌐 {{ i18n.lang().toUpperCase() }}</a>
            <button type="button" class="btn-ghost !py-1.5 !px-2.5 text-xs" (click)="audio.toggleRain()" [title]="i18n.t('rainAmbience')">
              {{ audio.rainActive() ? '🌧' : '🔇' }}
            </button>
            <a routerLink="/auth/login" class="btn-ghost !py-1.5 !px-3.5 text-xs hidden sm:inline-flex">{{ i18n.t('login') }}</a>
            <button type="button" class="btn-crimson !py-2 !px-4 text-xs" (click)="playDemo()" [disabled]="launching()">
              {{ launching() ? i18n.t('openingFile') : i18n.t('startInvestigation') }}
            </button>
          </div>
        </div>
      </header>

      <!-- Hero: Cinematic Noir Detective Office -->
      <section class="relative min-h-[88vh] flex items-center justify-center overflow-hidden border-b border-[#293241]">
        <!-- Atmospheric Rain & Lighting -->
        <div class="absolute inset-0 bg-[radial-gradient(ellipse_at_25%_20%,rgba(220,38,38,0.16),transparent_52%),radial-gradient(ellipse_at_75%_30%,rgba(212,175,55,0.12),transparent_48%),linear-gradient(180deg,#080B12_0%,#0E131D_60%,#080B12_100%)]"></div>
        <div class="rain-overlay absolute inset-0 pointer-events-none opacity-60"></div>

        <!-- Subtle Background Evidence Board Threads SVG -->
        <svg class="absolute inset-0 w-full h-full opacity-20 pointer-events-none" viewBox="0 0 1200 700" preserveAspectRatio="xMidYMid slice">
          <line x1="180" y1="160" x2="540" y2="280" stroke="#DC2626" stroke-width="1.5" stroke-dasharray="6 4"/>
          <line x1="540" y1="280" x2="960" y2="190" stroke="#DC2626" stroke-width="1.5"/>
          <line x1="540" y1="280" x2="360" y2="520" stroke="#D4AF37" stroke-width="1" stroke-dasharray="4 4"/>
          <line x1="960" y1="190" x2="860" y2="500" stroke="#DC2626" stroke-width="1.2"/>
          <circle cx="180" cy="160" r="6" fill="#DC2626"/>
          <circle cx="540" cy="280" r="7" fill="#D4AF37"/>
          <circle cx="960" cy="190" r="6" fill="#DC2626"/>
          <circle cx="360" cy="520" r="5" fill="#D4AF37"/>
          <circle cx="860" cy="500" r="5" fill="#DC2626"/>
        </svg>

        <div class="relative z-10 max-w-6xl mx-auto px-4 sm:px-6 py-20 grid lg:grid-cols-12 gap-10 items-center">
          <div class="lg:col-span-7 hero-stagger">
            <span class="dossier-stamp inline-block text-[10px] px-3 py-1 rounded mb-5">
              {{ i18n.t('heroBadge') }}
            </span>
            <h1 class="font-display text-4xl sm:text-6xl lg:text-7xl font-extrabold tracking-[0.06em] leading-[1.06] text-[#F8FAFC]">
              MINDCRIME <span class="text-[#DC2626]">AI</span>
            </h1>
            <p class="font-display text-lg sm:text-2xl text-[#D4AF37] mt-4 tracking-wide">
              {{ i18n.t('tagline') }}
            </p>
            <p class="text-[#94A3B8] text-sm sm:text-base leading-relaxed mt-5 max-w-xl">
              {{ i18n.t('heroDesc') }}
            </p>

            <div class="flex flex-wrap items-center gap-3 mt-8">
              <button type="button" class="btn-crimson !py-3 !px-6 text-sm" (click)="playDemo()" [disabled]="launching()">
                {{ launching() ? i18n.t('openingFile') : i18n.t('startInvestigation') }}
              </button>
              <button type="button" class="btn-gold !py-3 !px-6 text-sm" (click)="playDemo()" [disabled]="launching()">
                {{ i18n.t('playDemo') }}
              </button>
              <a href="#how-it-works" class="btn-ghost !py-3 !px-5 text-sm">
                {{ i18n.t('watchHow') }}
              </a>
            </div>
            <p class="font-meta text-[11px] text-[#94A3B8] mt-4">
              {{ i18n.t('heroFootnote') }}
            </p>
          </div>

          <!-- Interactive Dossier Preview Card -->
          <div class="lg:col-span-5 hero-stagger">
            <div class="noir-card rounded-xl p-5 sm:p-6 border border-[#D4AF37]/30 relative">
              <div class="flex items-center justify-between mb-4 border-b border-[#293241] pb-3">
                <div>
                  <span class="font-meta text-[10px] text-[#D4AF37] tracking-widest uppercase">Active File • MC-2026-001</span>
                  <h2 class="font-display text-lg font-bold text-[#F8FAFC]">The Midnight Mansion</h2>
                </div>
                <span class="dossier-stamp text-[9px] px-2 py-0.5 rounded">OPEN</span>
              </div>

              <div class="space-y-3 text-xs font-doc">
                <div class="p-3 rounded bg-[#0C1018] border border-[#293241]">
                  <span class="text-[#94A3B8]">DETECTIVE:</span>
                  <span class="text-[#F8FAFC]"> Where were you at 10:15 PM?</span>
                </div>
                <div class="p-3 rounded bg-[#1A1318] border border-[#DC2626]/40">
                  <div class="flex items-center justify-between mb-1">
                    <span class="text-[#FCA5A5] font-semibold">MICHAEL CARTER</span>
                    <span class="text-[10px] text-[#F59E0B] uppercase">Stress: Elevated</span>
                  </div>
                  <p class="text-[#F8FAFC]">"I had already left the mansion at 9:30 PM. Check the main gate if you like."</p>
                </div>
                <div class="p-3 rounded bg-[#0D1A16] border border-[#22C55E]/40 flex items-center justify-between gap-2">
                  <div>
                    <span class="text-[#22C55E] font-semibold text-[10px] uppercase block">Contradiction Flagged</span>
                    <span class="text-[#E2E8F0]">East Gate Keypad #02 logged entry at 22:14.</span>
                  </div>
                  <span class="text-[#D4AF37] font-bold">⚡</span>
                </div>
              </div>

              <div class="mt-4 pt-3 border-t border-[#293241] flex items-center justify-between text-[11px] font-meta text-[#94A3B8]">
                <span>4 Suspects • 8 Exhibits • 2 Scenes</span>
                <button type="button" (click)="playDemo()" class="text-[#D4AF37] hover:underline">Open Case →</button>
              </div>
            </div>
          </div>
        </div>
      </section>

      <!-- Game Modes Showcase -->
      <section id="modes" class="max-w-7xl mx-auto px-4 sm:px-6 py-20">
        <div class="mb-10">
          <span class="font-meta text-xs uppercase tracking-[0.2em] text-[#DC2626]">Investigation Divisions</span>
          <h2 class="font-display text-3xl sm:text-4xl font-bold mt-2">Choose Your Mystery Mode</h2>
        </div>

        <div class="grid sm:grid-cols-2 lg:grid-cols-4 gap-4">
          @for (mode of modes; track mode.title) {
            <div class="noir-card rounded-lg p-5 hover:border-[#D4AF37]/50 transition-all group">
              <div class="text-2xl mb-3">{{ mode.icon }}</div>
              <h3 class="font-display text-base font-bold text-[#F8FAFC] group-hover:text-[#D4AF37] transition-colors">{{ mode.title }}</h3>
              <p class="text-xs text-[#94A3B8] mt-2 leading-relaxed">{{ mode.desc }}</p>
              <span class="inline-block mt-3 font-meta text-[10px] uppercase tracking-wider px-2 py-0.5 rounded bg-[#0C1018] border border-[#293241]"
                [ngClass]="{
                  'text-[#22C55E]': mode.status === 'Playable',
                  'text-[#38BDF8]': mode.status === 'Generator',
                  'text-[#F59E0B]': mode.status === 'Roadmap'
                }">
                {{ mode.status }}
              </span>
            </div>
          }
        </div>
      </section>

      <!-- How It Works -->
      <section id="how-it-works" class="bg-[#0C1018] border-y border-[#293241]">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 py-20">
          <div class="mb-12">
            <span class="font-meta text-xs uppercase tracking-[0.2em] text-[#D4AF37]">Case Protocol</span>
            <h2 class="font-display text-3xl sm:text-4xl font-bold mt-2">How MindCrime AI Works</h2>
          </div>

          <div class="grid md:grid-cols-4 gap-6">
            @for (step of steps; track step.num) {
              <div class="noir-card rounded-lg p-6 relative">
                <span class="font-meta text-3xl font-bold text-[#DC2626]/40">{{ step.num }}</span>
                <h3 class="font-display text-lg font-bold mt-2">{{ step.title }}</h3>
                <p class="text-xs text-[#94A3B8] mt-2 leading-relaxed">{{ step.desc }}</p>
              </div>
            }
          </div>
        </div>
      </section>

      <!-- Difficulty Matrix -->
      <section id="difficulty" class="max-w-7xl mx-auto px-4 sm:px-6 py-20">
        <div class="mb-8">
          <span class="font-meta text-xs uppercase tracking-[0.2em] text-[#38BDF8]">Clearance Levels</span>
          <h2 class="font-display text-3xl font-bold mt-2">Difficulty Scales Real Gameplay</h2>
        </div>

        <div class="noir-card rounded-xl overflow-x-auto">
          <table class="w-full text-left text-xs sm:text-sm min-w-[640px]">
            <thead class="bg-[#0C1018] text-[#D4AF37] font-meta uppercase text-[11px] border-b border-[#293241]">
              <tr>
                <th class="p-4">Feature</th>
                <th class="p-4">Rookie</th>
                <th class="p-4">Detective</th>
                <th class="p-4">Expert</th>
                <th class="p-4">Legendary</th>
              </tr>
            </thead>
            <tbody class="divide-y divide-[#293241] text-[#E2E8F0]">
              <tr><td class="p-4 text-[#94A3B8]">Suspects</td><td class="p-4">3</td><td class="p-4">4–5</td><td class="p-4">6–8</td><td class="p-4">8–10</td></tr>
              <tr><td class="p-4 text-[#94A3B8]">Evidence Items</td><td class="p-4">5–6</td><td class="p-4">8–10</td><td class="p-4">12–15</td><td class="p-4">15–20</td></tr>
              <tr><td class="p-4 text-[#94A3B8]">Hints Allowed</td><td class="p-4 text-[#22C55E]">Unlimited</td><td class="p-4">3</td><td class="p-4 text-[#F59E0B]">1</td><td class="p-4 text-[#DC2626]">0</td></tr>
              <tr><td class="p-4 text-[#94A3B8]">False Clues</td><td class="p-4">None</td><td class="p-4">Few</td><td class="p-4">Several</td><td class="p-4">Complex</td></tr>
              <tr><td class="p-4 text-[#94A3B8]">XP Multiplier</td><td class="p-4 font-meta">1.0×</td><td class="p-4 font-meta text-[#D4AF37]">1.5×</td><td class="p-4 font-meta text-[#F59E0B]">2.0×</td><td class="p-4 font-meta text-[#DC2626]">3.0×</td></tr>
            </tbody>
          </table>
        </div>
      </section>

      <!-- FAQ -->
      <section id="faq" class="max-w-4xl mx-auto px-4 sm:px-6 pb-20">
        <h2 class="font-display text-3xl font-bold mb-8">Frequently Asked Questions</h2>
        <div class="space-y-3">
          @for (item of faqs; track item.q) {
            <details class="noir-card rounded-lg p-5 group">
              <summary class="font-semibold text-sm cursor-pointer list-none flex items-center justify-between">
                <span>{{ item.q }}</span>
                <span class="text-[#D4AF37] group-open:rotate-45 transition-transform">+</span>
              </summary>
              <p class="text-xs text-[#94A3B8] mt-3 leading-relaxed">{{ item.a }}</p>
            </details>
          }
        </div>
      </section>

      <footer class="border-t border-[#293241] bg-[#06090F] py-8 px-4 text-center text-xs text-[#94A3B8]">
        <p class="font-display tracking-[0.15em] text-[#F8FAFC] mb-1">MINDCRIME <span class="text-[#DC2626]">AI</span></p>
        <p>{{ i18n.t('footerDisclaimer') }}</p>
      </footer>
    </div>
  `,
})
export class LandingComponent implements AfterViewInit {
  private readonly el = inject(ElementRef);
  private readonly auth = inject(AuthService);
  private readonly api = inject(ApiService);
  private readonly router = inject(Router);
  private readonly toast = inject(ToastService);
  readonly audio = inject(AudioService);
  readonly i18n = inject(I18nService);
  readonly launching = signal(false);

  readonly modes = [
    { icon: '🕯️', title: 'Murder Mystery', desc: 'Dissect locked-wing deaths, conflicting alibis, and poisoned decanters.', status: 'Playable' },
    { icon: '💎', title: 'Grand Theft', desc: 'Crack museum vault blackouts and track stolen diamonds.', status: 'Playable' },
    { icon: '💻', title: 'Cybercrime Lab', desc: 'Analyze simulated proxy logs and insider USB bridges in a safe sandbox.', status: 'Playable' },
    { icon: '🗄️', title: 'Cold Case Archive', desc: 'Reopen faded 1998 station ledgers and unsealed telegrams.', status: 'Playable' },
    { icon: '🏢', title: 'Corporate Conspiracy', desc: 'Unravel shell accounts, boardroom sabotage, and forged audits.', status: 'Generator' },
    { icon: '🌙', title: 'Supernatural Mystery', desc: 'Investigate uncanny manor events grounded in logical clues.', status: 'Generator' },
    { icon: '✨', title: 'Custom Mystery', desc: 'Pick location, era, category, and suspect count for a fresh case.', status: 'Generator' },
    { icon: '🤝', title: 'Multiplayer Rooms', desc: 'Collaborative evidence rooms planned behind feature flag.', status: 'Roadmap' },
  ];

  readonly steps = [
    { num: '01', title: 'Receive Dossier', desc: 'Every case locks its true culprit, motive, and timeline on the server before play begins.' },
    { num: '02', title: 'Explore Crime Scenes', desc: 'Zoom into interactive Phaser.js scenes with keyboard-accessible evidence hotspots.' },
    { num: '03', title: 'Interrogate Suspects', desc: 'Question characters with isolated memories and present discovered clues to break lies.' },
    { num: '04', title: 'Prove Your Verdict', desc: 'Wire your evidence board, reconstruct the timeline, and earn a 100-point detective grade.' },
  ];

  readonly faqs = [
    {
      q: 'Can I play without setting up an AI API key?',
      a: 'Yes. MindCrime AI runs out of the box in clearly labeled Mock/Demo AI mode with curated playable cases like The Midnight Mansion Mystery and deterministic suspect dialogues.',
    },
    {
      q: 'Can the AI cheat or change the culprit mid-game?',
      a: 'Never. The actual culprit, authoritative timeline, and scoring rubric are locked in the backend database before the investigation starts. AI agents handle narrative and dialogue only.',
    },
    {
      q: 'Do suspects know what other suspects told me?',
      a: 'No. Every suspect has a strictly isolated memory namespace. They only learn about clues if you personally present discovered evidence during their interrogation.',
    },
    {
      q: 'How is live Google Gemini AI enabled?',
      a: 'Set AI_PROVIDER=gemini, GEMINI_API_KEY, GEMINI_CHAT_MODEL, and GEMINI_CASE_MODEL in your backend .env file. Credentials are never exposed to the browser.',
    },
  ];

  ngAfterViewInit(): void {
    if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    gsap.from(this.el.nativeElement.querySelectorAll('.hero-stagger'), {
      y: 22,
      opacity: 0,
      duration: 0.75,
      stagger: 0.14,
      ease: 'power3.out',
      clearProps: 'transform',
    });
  }

  async playDemo(): Promise<void> {
    this.launching.set(true);
    try {
      await this.auth.ensureSession();
      this.toast.success('Clearance granted. Opening The Midnight Mansion Mystery...');
      const session = await this.api.createSession('case_midnight_mansion', 'detective');
      await this.router.navigate(['/play', session.id, 'scene']);
    } catch {
      this.toast.error('Could not reach headquarters backend. Please verify the server is running.');
      await this.router.navigate(['/cases']);
    } finally {
      this.launching.set(false);
    }
  }
}
