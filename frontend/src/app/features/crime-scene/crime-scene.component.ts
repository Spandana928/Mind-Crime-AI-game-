import { Component, OnInit, effect, inject, signal } from '@angular/core';
import { CommonModule } from '@angular/common';
import { ActivatedRoute } from '@angular/router';
import { ApiService } from '../../core/services/api.service';
import { AudioService } from '../../core/services/audio.service';
import { ToastService } from '../../core/services/toast.service';
import { I18nService } from '../../core/services/i18n.service';
import { CaseWorkspaceComponent } from '../../layouts/case-workspace.component';
import { CrimeScene, CrimeSceneHotspot, EvidencePublic } from '../../core/models/game.models';

@Component({
  selector: 'mc-crime-scene',
  standalone: true,
  imports: [CommonModule],
  template: `
    <div class="grid lg:grid-cols-12 gap-5">
      <!-- Illustrated Interactive 2D Crime Scene Viewport -->
      <div class="lg:col-span-8 space-y-3">
        <!-- Scene Switcher & Zoom Controls -->
        <div class="flex flex-wrap items-center justify-between gap-2">
          <div class="flex flex-wrap gap-2">
            @for (sc of scenes(); track sc.id) {
              <button
                type="button"
                class="px-3.5 py-1.5 rounded-md text-xs font-medium border transition-all"
                [ngClass]="activeScene()?.id === sc.id
                  ? 'bg-[#DC2626]/20 border-[#DC2626] text-[#F8FAFC]'
                  : 'bg-[#10151F] border-[#293241] text-[#94A3B8] hover:text-white'"
                (click)="selectScene(sc)"
              >
                {{ sc.title }}
              </button>
            }
          </div>
          <div class="flex items-center gap-1.5">
            <button type="button" class="btn-ghost !px-2.5 !py-1 text-xs" (click)="adjustZoom(-0.2)" [disabled]="zoom() <= 1">{{ i18n.t('zoomOut') }}</button>
            <button type="button" class="btn-ghost !px-2.5 !py-1 text-xs" (click)="adjustZoom(0.2)" [disabled]="zoom() >= 2.2">{{ i18n.t('zoomIn') }}</button>
            <button type="button" class="btn-ghost !px-2.5 !py-1 text-xs" (click)="resetView()" [disabled]="zoom() === 1 && panX() === 0 && panY() === 0">{{ i18n.t('resetView') }}</button>
          </div>
        </div>

        <div class="noir-card rounded-xl overflow-hidden border border-[#293241] relative">
          @if (loadingScene()) {
            <div class="w-full h-[360px] sm:h-[480px] flex flex-col items-center justify-center bg-[#080B12] gap-3">
              <div class="w-10 h-10 rounded-full border-2 border-[#D4AF37] border-t-transparent animate-spin"></div>
              <p class="font-meta text-xs text-[#D4AF37]">{{ i18n.t('reconstructingScene') }}</p>
            </div>
          } @else {
            @if (activeScene(); as sc) {
            <!-- Zoomable / Pannable Animated Scene Stage -->
            <div
              class="relative w-full aspect-[16/9] max-h-[520px] bg-[#080B12] overflow-hidden select-none"
              [class.cursor-grab]="zoom() > 1 && !dragging()"
              [class.cursor-grabbing]="dragging()"
              (pointerdown)="onDragStart($event)"
              (pointermove)="onDragMove($event)"
              (pointerup)="onDragEnd()"
              (pointerleave)="onDragEnd()"
            >
              <div
                class="relative w-full h-full transition-transform duration-150 ease-out origin-center"
                [style.transform]="'translate(' + panX() + 'px,' + panY() + 'px) scale(' + zoom() + ')'"
              >
                <!-- Story-Based Illustrated Background -->
                <img
                  [src]="sceneImageSrc(sc)"
                  [alt]="sc.title"
                  class="w-full h-full object-cover block"
                  draggable="false"
                  (error)="onSceneImgError($event)"
                />

                <!-- Subtle Atmospheric Animated Overlays -->
                @if (sc.theme === 'mansion_study' || sc.theme === 'mansion_grounds') {
                  <div class="rain-overlay absolute inset-0 pointer-events-none opacity-45"></div>
                }
                @if (sc.theme === 'mansion_grounds' || sc.theme === 'train_station') {
                  <div class="scene-fog-layer absolute inset-x-0 bottom-0 h-2/5 pointer-events-none bg-gradient-to-t from-[#080B12]/70 via-[#334155]/20 to-transparent"></div>
                }
                <div
                  class="scene-lamp-glow absolute inset-0 pointer-events-none"
                  [ngStyle]="{
                    background: sc.theme === 'cyber_lab'
                      ? 'radial-gradient(circle at 68% 45%, rgba(56,189,248,0.22), transparent 52%)'
                      : sc.theme === 'museum_vault'
                      ? 'radial-gradient(circle at 48% 50%, rgba(220,38,38,0.22), transparent 48%)'
                      : 'radial-gradient(circle at 46% 48%, rgba(212,175,55,0.22), transparent 52%)'
                  }"
                ></div>

                <!-- Interactive Object Hotspots Aligned Over Scene -->
                @for (hs of sc.hotspots; track hs.id) {
                  <button
                    type="button"
                    class="group absolute -translate-x-1/2 -translate-y-1/2 z-20 focus:outline-none"
                    [style.left.%]="hs.x * 100"
                    [style.top.%]="hs.y * 100"
                    (click)="inspectHotspot(hs); $event.stopPropagation()"
                    [attr.aria-label]="hs.label"
                  >
                    <!-- Pulsing ring -->
                    @if (!hs.discovered) {
                      <span class="hotspot-ring-pulse absolute left-1/2 top-1/2 w-10 h-10 rounded-full border-2 border-[#D4AF37]"></span>
                    }
                    <!-- Center node -->
                    <span
                      class="relative flex items-center justify-center w-8 h-8 rounded-full border-2 transition-transform duration-200 group-hover:scale-125 shadow-lg"
                      [ngClass]="hs.discovered
                        ? 'bg-[#22C55E]/30 border-[#22C55E] text-[#86EFAC]'
                        : 'bg-[#080B12]/75 border-[#D4AF37] text-[#F6E08A]'"
                    >
                      <span class="text-xs font-bold">{{ hs.discovered ? '✓' : '●' }}</span>
                    </span>
                    <!-- Hover/Focus tooltip -->
                    <span class="pointer-events-none absolute left-1/2 -translate-x-1/2 -top-8 whitespace-nowrap rounded px-2 py-0.5 text-[10px] font-meta bg-[#080B12]/90 border border-[#D4AF37]/50 text-[#F8FAFC] opacity-90 sm:opacity-0 sm:group-hover:opacity-100 sm:group-focus-visible:opacity-100 transition-opacity shadow-md">
                      {{ hs.label }}
                    </span>
                  </button>
                }
              </div>
            </div>

            <div class="px-4 py-3 bg-[#0C1018] border-t border-[#293241] flex flex-col sm:flex-row sm:items-center justify-between gap-2">
              <div>
                <h2 class="font-display text-sm font-bold text-[#F8FAFC]">{{ sc.title }}</h2>
                <p class="text-xs text-[#94A3B8]">{{ sc.description }}</p>
              </div>
              <span class="font-meta text-[10px] uppercase text-[#D4AF37] shrink-0">{{ i18n.t('clickMarkersHint') }}</span>
            </div>
            }
          }
        </div>
      </div>

      <!-- Keyboard-Accessible Hotspots & Exhibit Close-Up Panel -->
      <div class="lg:col-span-4 space-y-4">
        <div class="noir-card rounded-xl p-4">
          <h3 class="font-meta text-[11px] uppercase tracking-widest text-[#D4AF37] mb-3">
            {{ i18n.t('hotspotsTitle') }}
          </h3>
          <div class="space-y-2">
            @for (hs of activeScene()?.hotspots || []; track hs.id) {
              <button
                type="button"
                class="w-full text-left p-3 rounded-lg border transition-all flex items-start justify-between gap-3"
                [ngClass]="hs.discovered
                  ? 'bg-[#0D1A16]/70 border-[#22C55E]/40 text-[#E2E8F0]'
                  : 'bg-[#0C1018] border-[#293241] hover:border-[#D4AF37]/60 text-[#F8FAFC]'"
                (click)="inspectHotspot(hs)"
              >
                <div>
                  <span class="text-xs font-semibold block">{{ hs.label }}</span>
                  <span class="text-[11px] text-[#94A3B8] block mt-0.5">{{ hs.description || '' }}</span>
                </div>
                <span class="font-meta text-[9px] uppercase px-1.5 py-0.5 rounded shrink-0"
                  [ngClass]="hs.discovered ? 'bg-[#22C55E]/20 text-[#22C55E]' : 'bg-[#D4AF37]/20 text-[#F6E08A]'">
                  {{ hs.discovered ? i18n.t('loggedBtn') : i18n.t('inspectBtn') }}
                </span>
              </button>
            }
          </div>
        </div>

        @if (inspectedEvidence(); as ev) {
          <div class="noir-card rounded-xl p-4 border-l-4 border-l-[#D4AF37] space-y-2.5 animate-fade-in">
            <div class="flex items-center justify-between">
              <span class="font-meta text-[10px] uppercase tracking-widest text-[#22C55E]">{{ i18n.t('exhibitSecured') }}</span>
              <button type="button" class="text-xs text-[#94A3B8] hover:text-white" (click)="inspectedEvidence.set(null)">✕</button>
            </div>
            <h4 class="font-display text-base font-bold text-[#F8FAFC]">{{ ev.title }}</h4>
            <p class="text-xs text-[#CBD5E1] leading-relaxed">{{ ev.description }}</p>
            @if (ev.document_text) {
              <div class="evidence-paper rounded-md p-3 text-[11px] leading-relaxed">{{ ev.document_text }}</div>
            }
          </div>
        }
      </div>
    </div>
  `,
})
export class CrimeSceneComponent implements OnInit {
  private readonly route = inject(ActivatedRoute);
  private readonly api = inject(ApiService);
  private readonly audio = inject(AudioService);
  private readonly toast = inject(ToastService);
  readonly i18n = inject(I18nService);
  private readonly workspace = inject(CaseWorkspaceComponent, { optional: true });

  readonly sessionId = signal('');
  readonly scenes = signal<CrimeScene[]>([]);
  readonly activeScene = signal<CrimeScene | null>(null);
  readonly inspectedEvidence = signal<EvidencePublic | null>(null);
  readonly loadingScene = signal(false);

  readonly zoom = signal(1);
  readonly panX = signal(0);
  readonly panY = signal(0);
  readonly dragging = signal(false);

  private dragStartX = 0;
  private dragStartY = 0;
  private loadSeq = 0;

  constructor() {
    effect(() => {
      const _lang = this.i18n.lang();
      if (this.sessionId() && _lang) {
        this.loadScenes();
      }
    });
  }

  async ngOnInit(): Promise<void> {
    const sid = this.route.parent?.snapshot.paramMap.get('sessionId') || '';
    this.sessionId.set(sid);
    if (sid) {
      await this.loadScenes();
    }
  }

  sceneImageSrc(sc: CrimeScene): string {
    if (sc.background_asset && sc.background_asset.startsWith('assets/')) {
      return sc.background_asset;
    }
    const map: Record<string, string> = {
      mansion_study: 'assets/crime-scenes/mansion-study.jpg',
      mansion_grounds: 'assets/crime-scenes/mansion-grounds.jpg',
      museum_vault: 'assets/crime-scenes/museum-vault.jpg',
      cyber_lab: 'assets/crime-scenes/cyber-lab.jpg',
      train_station: 'assets/crime-scenes/train-station.svg',
    };
    return map[sc.theme] || 'assets/crime-scenes/mansion-study.jpg';
  }

  onSceneImgError(event: Event): void {
    const img = event.target as HTMLImageElement;
    if (!img.dataset['fallbackApplied']) {
      img.dataset['fallbackApplied'] = '1';
      img.src = 'assets/crime-scenes/train-station.svg';
    }
  }

  private async loadScenes(): Promise<void> {
    const seq = ++this.loadSeq;
    const lang = this.i18n.lang();
    if (!this.scenes().length) this.loadingScene.set(true);
    try {
      const list = await this.api.getScenes(this.sessionId());
      if (seq !== this.loadSeq || lang !== this.i18n.lang()) return;
      this.scenes.set(list);
      if (list.length) {
        const currentId = this.activeScene()?.id;
        this.activeScene.set(list.find((s) => s.id === currentId) || list[0]);
      }
    } catch {
      this.toast.error('Unable to load crime scenes.');
    } finally {
      if (seq === this.loadSeq) this.loadingScene.set(false);
    }
  }

  selectScene(sc: CrimeScene): void {
    this.activeScene.set(sc);
    this.resetView();
  }

  adjustZoom(delta: number): void {
    const next = Math.min(2.2, Math.max(1, Number((this.zoom() + delta).toFixed(2))));
    this.zoom.set(next);
    if (next === 1) {
      this.panX.set(0);
      this.panY.set(0);
    }
  }

  resetView(): void {
    this.zoom.set(1);
    this.panX.set(0);
    this.panY.set(0);
  }

  onDragStart(e: PointerEvent): void {
    if (this.zoom() <= 1) return;
    this.dragging.set(true);
    this.dragStartX = e.clientX - this.panX();
    this.dragStartY = e.clientY - this.panY();
  }

  onDragMove(e: PointerEvent): void {
    if (!this.dragging()) return;
    const maxPan = 220 * (this.zoom() - 1);
    this.panX.set(Math.max(-maxPan, Math.min(maxPan, e.clientX - this.dragStartX)));
    this.panY.set(Math.max(-maxPan, Math.min(maxPan, e.clientY - this.dragStartY)));
  }

  onDragEnd(): void {
    this.dragging.set(false);
  }

  async inspectHotspot(hs: CrimeSceneHotspot): Promise<void> {
    if (!hs.evidence_id) return;
    try {
      const ev = await this.api.discoverEvidence(this.sessionId(), hs.evidence_id, this.activeScene()?.id, hs.id);
      this.inspectedEvidence.set(ev);
      this.audio.playDiscovery();
      this.toast.success(ev.title);
      await this.loadScenes();
      await this.workspace?.refreshSession();
    } catch {
      this.toast.error('Failed to log this exhibit.');
    }
  }
}
