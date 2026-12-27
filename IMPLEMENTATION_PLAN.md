# MindCrime AI — Implementation Plan

> **Tagline:** Everyone has a secret. Can you uncover the truth?

## 1. Executive Summary

MindCrime AI is a full-stack, responsive, installable Progressive Web Application (PWA) for AI-powered detective mystery investigations. It combines deterministic server-authoritative game rules with a multi-agent LangGraph AI orchestration layer (supporting Google Gemini API, OpenAI-compatible providers, and a rich deterministic local mock provider so the entire game runs out of the box with zero paid API keys).

## 2. Environment Assessment

- **Target Directory:** `d:\ANTIGRAVITYYYYYYY\MindCrime AI` (empty directory at project start)
- **Node.js:** `v22.14.0`
- **npm:** `11.16.0` (invoke via `npm.cmd` on Windows PowerShell where `System32\npm` may shadow it)
- **Python:** `3.12.5`
- **Git:** `2.45.2.windows.1`
- **Docker:** Not installed in local environment (Dockerfiles and `docker-compose.yml` are generated and documented for containerized/CI deployment)

## 3. Architecture Decisions

1. **Frontend (Angular 20+ Standalone + Signals):**
   - Angular 20+ standalone components, Signals for reactive state, RxJS for HTTP/SSE streams, Angular Router with lazy-loaded feature routes, Reactive Forms, Angular Service Worker (`@angular/pwa`).
   - Tailwind CSS + custom SCSS noir design system (Cinzel / Playfair Display, Inter, IBM Plex Mono, JetBrains Mono).
   - **Phaser.js** for interactive 2D crime-scene exploration with normalized hotspot coordinates and full keyboard-accessible alternatives.
   - **Cytoscape.js** for the interactive evidence relationship board (drag/drop, typed edges, contradiction highlighting, auto-save, reset, export).
   - **Chart.js** for detective statistics and accuracy visualizations.
   - **GSAP** for cinematic animations (respecting `prefers-reduced-motion`).
   - **Howler.js** for rain/office/interrogation ambience and SFX with independent volume & mute controls (using synthesized Web Audio fallback assets so audio works offline with zero external dependencies).
   - **Lucide icons** (`lucide-angular`).
   - Extensible **i18n** service supporting English, Hindi, and Kannada with canonical case ID preservation.

2. **Backend (Python 3.12 + FastAPI + SQLAlchemy 2.x + Alembic):**
   - Modular clean architecture: `config/`, `api/v1/`, `agents/`, `workflows/`, `game_engine/`, `providers/`, `prompts/`, `models/`, `schemas/`, `repositories/`, `services/`, `database/`, `security/`, `middleware/`, `utils/`.
   - **Authoritative State:** PostgreSQL (Supabase-compatible, with optional `pgvector` support) for production, and automatic SQLite (`aiosqlite`) fallback for zero-config local development and CI tests.
   - **Caching / Rate Limiting:** Redis when `REDIS_URL` is configured, with graceful in-memory TTL fallback for local development.
   - **Authentication:** Supabase JWT verification (issuer, audience, signature, expiration), RBAC (`player`, `admin`), and signed local guest-session tokens so guests can play the full experience seamlessly without external credentials.
   - **Security Boundaries:**
     - `case_solutions` and private suspect/evidence metadata are never included in public API responses before session completion/abandonment.
     - Deterministic backend scoring, evidence discovery validation, hint quotas, idempotent accusation submission, and duplicate-XP protection.
     - Prompt-injection framing and post-generation fact-ID/disclosure-permission validation for every suspect turn.

3. **Multi-Agent AI & LangGraph Orchestration:**
   - Configurable provider abstraction (`AI_PROVIDER=mock|gemini|openai`). No hardcoded deprecated model names — configured via `GEMINI_CASE_MODEL`, `GEMINI_CHAT_MODEL`, `OPENAI_MODEL`.
   - Separate LangGraph workflows for:
     - Case Generation (Generate → Schema Check → Reference/Timeline Check → Solvability Check → Repair/Retry bounded by `MAX_AI_RETRIES` → Persist immutable solution → Return public briefing).
     - Interrogation (Validate → Load suspect + isolated memory + authorized facts → Generate structured response → Validate boundaries → Update emotion/trust/stress → Persist).
     - Hint Generation (Progressive L1/L2/L3 without leaking the culprit).
     - Evaluation (Deterministic objective scoring + bounded AI reasoning feedback → Idempotent XP award).
   - Specialized agents: Case Generator, Case Validator, Game Master, Suspect Agent, Evidence Agent, Memory Manager, Contradiction Detector, Emotion/Behavior Controller, Hint Agent, Evaluation Agent, Narrator Agent, Asset Director.
   - SSE streaming endpoint for real-time interrogation typing with cancellation/retry support.

4. **Curated Demo Case & Game Modes:**
   - Flagship curated case: **The Midnight Mansion Mystery** (4 suspects: Emily Wilson, Daniel Wilson, Michael Carter, Sarah Brown; 3 explorable crime scenes; 8 rich evidence items; hidden authoritative timeline; contradiction chains; progressive hints; independently corroborating proof that Michael Carter is the culprit — never relying on motive + alibi alone).
   - Additional curated/mock-generated cases across modes: Murder Mystery, Grand Theft, Missing Person, Cybercrime Investigation (fictional sandbox), Corporate Conspiracy, Supernatural Mystery, Cold Case, Custom Mystery, and Daily Detective Challenge.
   - Difficulty system (Rookie, Detective, Expert, Legendary) wired directly to suspect count, evidence count, hint allowance, false clues, behavior complexity, optional timer, and XP multiplier.

## 4. Phased Delivery

- **Phase 1 — Foundation:** Monorepo structure, `.env.example`, `docker-compose.yml`, CI workflows, architecture docs, backend & frontend scaffolding.
- **Phase 2 — Core Playable Game (MVP):** Full backend game engine, curated *Midnight Mansion Mystery*, guest mode, landing page, dashboard, case selection, briefing, Phaser crime scene, evidence locker, interrogation room, final accusation, scoring, results.
- **Phase 3 — Live AI Integration:** Provider abstraction (`mock`, `gemini` via `google-genai`, `openai`), LangGraph workflows, all 12 specialized agents, SSE streaming, isolated character memory, hint & evaluation agents.
- **Phase 4 — Advanced Investigation Tools:** Cytoscape evidence board, contradiction detector, timeline reconstruction, detective notebook, emotional state transitions, custom & daily challenge modes.
- **Phase 5 — Auth & Gamification:** Supabase JWT verification, profiles, stats, XP, ranks, 12 achievements, global/weekly/daily leaderboards, account deletion.
- **Phase 6 — Immersive Features:** Voice interrogation (Web Speech API / MediaRecorder + TTS fallback), Howler/Web Audio ambience, GSAP noir animations, EN/HI/KN i18n, PWA manifest & service worker.
- **Phase 7 — Advanced & Admin Readiness:** Protected admin dashboard endpoints & UI shell, feature flags/entitlements, multiplayer architecture stub behind `ENABLE_MULTIPLAYER=false`.
- **Phase 8 — Testing, Security & Production Readiness:** Pytest unit/API/AI/security suite, Playwright E2E spec, build verification, live browser inspection across desktop & mobile, screenshots, final documentation.
