import { Injectable, signal } from '@angular/core';

/** Audio engine providing noir rain ambience & crisp detective SFX via Web Audio API fallback (zero external asset failures). */
@Injectable({ providedIn: 'root' })
export class AudioService {
  readonly muted = signal(false);
  readonly ambienceVolume = signal(0.28);
  readonly sfxVolume = signal(0.5);
  readonly rainActive = signal(false);

  private ctx: AudioContext | null = null;
  private rainNode: AudioNode | null = null;
  private rainGain: GainNode | null = null;

  private ensureContext(): AudioContext | null {
    if (typeof window === 'undefined') return null;
    if (!this.ctx) {
      const AC = window.AudioContext || (window as unknown as { webkitAudioContext: typeof AudioContext }).webkitAudioContext;
      if (AC) this.ctx = new AC();
    }
    if (this.ctx && this.ctx.state === 'suspended') {
      this.ctx.resume().catch(() => undefined);
    }
    return this.ctx;
  }

  toggleRain(): void {
    if (this.rainActive()) {
      this.stopRain();
    } else {
      this.startRain();
    }
  }

  startRain(): void {
    if (this.muted() || this.rainActive()) return;
    const ctx = this.ensureContext();
    if (!ctx) return;

    const bufferSize = ctx.sampleRate * 2;
    const buffer = ctx.createBuffer(1, bufferSize, ctx.sampleRate);
    const data = buffer.getChannelData(0);
    for (let i = 0; i < bufferSize; i++) {
      data[i] = (Math.random() * 2 - 1) * 0.35;
    }

    const noise = ctx.createBufferSource();
    noise.buffer = buffer;
    noise.loop = true;

    const filter = ctx.createBiquadFilter();
    filter.type = 'lowpass';
    filter.frequency.value = 650;

    const gain = ctx.createGain();
    gain.gain.value = this.ambienceVolume() * 0.14;

    noise.connect(filter);
    filter.connect(gain);
    gain.connect(ctx.destination);
    noise.start();

    this.rainNode = noise;
    this.rainGain = gain;
    this.rainActive.set(true);
  }

  stopRain(): void {
    try {
      (this.rainNode as AudioBufferSourceNode | null)?.stop();
    } catch {
      // Ignore
    }
    this.rainNode = null;
    this.rainGain = null;
    this.rainActive.set(false);
  }

  setAmbienceVolume(vol: number): void {
    this.ambienceVolume.set(vol);
    if (this.rainGain) {
      this.rainGain.gain.value = this.muted() ? 0 : vol * 0.14;
    }
  }

  toggleMute(): void {
    const next = !this.muted();
    this.muted.set(next);
    if (this.rainGain) {
      this.rainGain.gain.value = next ? 0 : this.ambienceVolume() * 0.14;
    }
  }

  playTone(freq: number, duration = 0.16, type: OscillatorType = 'sine'): void {
    if (this.muted()) return;
    const ctx = this.ensureContext();
    if (!ctx) return;
    const osc = ctx.createOscillator();
    const gain = ctx.createGain();
    osc.type = type;
    osc.frequency.value = freq;
    gain.gain.setValueAtTime(this.sfxVolume() * 0.08, ctx.currentTime);
    gain.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + duration);
    osc.connect(gain);
    gain.connect(ctx.destination);
    osc.start();
    osc.stop(ctx.currentTime + duration);
  }

  playDiscovery(): void {
    this.playTone(523, 0.12, 'triangle');
    setTimeout(() => this.playTone(659, 0.22, 'triangle'), 90);
  }

  playVerdict(solved: boolean): void {
    if (solved) {
      this.playTone(392, 0.2, 'triangle');
      setTimeout(() => this.playTone(523, 0.25, 'triangle'), 160);
      setTimeout(() => this.playTone(659, 0.45, 'triangle'), 340);
    } else {
      this.playTone(220, 0.35, 'sawtooth');
      setTimeout(() => this.playTone(175, 0.5, 'sawtooth'), 220);
    }
  }
}
