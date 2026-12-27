# MindCrime AI — Task Checklist

## Phase 1: Foundation
- [x] Inspect target workspace and installed toolchains
- [x] Create `IMPLEMENTATION_PLAN.md` and `TASKS.md`
- [x] Create `ARCHITECTURE.md` and `DEPLOYMENT.md`
- [x] Create `.env.example`, `.gitignore`, `docker-compose.yml`, `.github/workflows/ci.yml`
- [x] Initialize `backend/` (FastAPI, SQLAlchemy 2.x, Alembic, Ruff, Pytest)
- [x] Initialize `frontend/` (Angular 20.1, Tailwind CSS, SCSS noir theme, PWA)

## Phase 2: Core Playable Game (MVP)
- [x] Database models & Alembic migrations (all core tables)
- [x] Curated *The Midnight Mansion Mystery* seed data + 3 additional curated cases
- [x] Deterministic game engine (evidence discovery, hints, scoring, XP, ranks, achievements)
- [x] REST APIs under `/api/v1` + `/health` + `/ready` + OpenAPI docs
- [x] Landing page (cinematic noir detective office hero, modes, preview, FAQ)
- [x] Authentication pages (Login, Register, Forgot, Guest Demo)
- [x] Detective Dashboard (stats, Chart.js chart, active case, daily challenge, quick actions)
- [x] Case Selection & Custom Mystery generator UI
- [x] Case Briefing (confidential dossier reveal)
- [x] Interactive Crime Scene (Phaser.js + normalized hotspots + keyboard alternatives)
- [x] Evidence Locker (categories, search, filter, inspection panel, notes)
- [x] Interrogation Room (desktop 3-panel + responsive, SSE streaming, present evidence)
- [x] Final Accusation & confirmation dialog
- [x] Results & Case Reveal page (100-pt breakdown, timeline, solution reveal)

## Phase 3: Live AI Integration
- [x] AI provider abstraction (`mock`, `gemini` via `google-genai`, `openai`-compatible)
- [x] Structured Pydantic AI response schemas & reusable prompt templates
- [x] 12 specialized agents (Case Generator, Case Validator, Game Master, Suspect, Evidence, Memory Manager, Contradiction Detector, Emotion Controller, Hint, Evaluation, Narrator, Asset Director)
- [x] LangGraph workflows (case generation with bounded retry, interrogation, emotion update)
- [x] Per-suspect isolated memory & fact-disclosure boundary enforcement
- [x] Prompt-injection resistance & server-side validation
- [ ] Live Gemini API smoke test (pending `GEMINI_API_KEY` and model env vars)

## Phase 4: Advanced Investigation Tools
- [x] Interactive Evidence Board (Cytoscape.js, typed edges, persistence, reset, export)
- [x] Contradiction Detector API & UI panel
- [x] Timeline Reconstruction (player timeline vs hidden authoritative timeline)
- [x] Detective Notebook (autosave Markdown, pin, export `.md`)
- [x] Daily Detective Challenge & Custom Mystery generation

## Phase 5: Auth, Gamification & Leaderboards
- [x] Guest session tokens + local email/password bcrypt JWT + Supabase JWT secret verification + RBAC
- [x] Profile, Settings, Account Deletion
- [x] Ranks (9 tiers), 12 Achievements, idempotent XP transactions
- [x] Global, Weekly, Daily Challenge Leaderboards

## Phase 6: Immersive Features
- [x] Voice interrogation (Web Speech API + speech synthesis + text fallback)
- [x] Synthesized rain ambience & SFX via Web Audio API with independent mute/volume controls
- [x] GSAP cinematic animations & `prefers-reduced-motion` support
- [x] Multilingual i18n (English, Hindi, Kannada)
- [x] PWA manifest, icon, Angular Service Worker config

## Phase 7: Admin & Advanced Architecture
- [x] Protected Admin Dashboard endpoint & UI (requires server-verified `role='admin'`)
- [x] Feature flags (`ENABLE_PAYMENTS=false`, `ENABLE_MULTIPLAYER=false`, `ENABLE_IMAGE_GENERATION=false`)
- [ ] Multiplayer WebSocket rooms (deferred behind `ENABLE_MULTIPLAYER=false`)

## Phase 8: Verification & Documentation
- [x] Backend Alembic migration (`0001_initial_schema`) verified
- [x] Backend unit, LangGraph, API & security tests passed (4/4 in 2.06s)
- [x] Ruff lint passed (0 errors)
- [x] Angular 20 production build passed (331.17 kB initial bundle, 0 errors)
- [x] Live browser E2E verification passed (0 console errors, 0 failed network requests across 50 requests)
- [x] Fixed header responsive overflow at 862px tablet width (`app-shell.component.ts`)
- [x] Playwright E2E spec created (`e2e/mindcrime.spec.ts`)
- [x] Comprehensive `README.md`, `ARCHITECTURE.md`, `DEPLOYMENT.md`, `IMPLEMENTATION_PLAN.md`
