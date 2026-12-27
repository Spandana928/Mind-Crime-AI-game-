# MindCrime AI

> **Everyone has a secret. Can you uncover the truth?**

MindCrime AI is a full-stack, responsive, installable **Progressive Web Application (PWA)** for AI-powered detective mystery investigations. It combines a **server-authoritative deterministic game engine** with a **multi-agent LangGraph AI workflow** supporting Google Gemini, OpenAI-compatible providers, and a zero-cost deterministic **Mock/Demo AI** provider so you can play immediately without paid API keys.

---

## Key Features

- **Immutable Case Truth & Logical Solvability:** The actual culprit, motive, required evidence chain, contradictions, and authoritative timeline are locked in the backend database before gameplay begins.
- **Curated Playable Mysteries (Zero API Key Required):**
  - *The Midnight Mansion Mystery* (Murder Mystery — Detective)
  - *The Vanishing Crimson Star* (Grand Theft — Rookie)
  - *Ghost Packet: Operation Mirror* (Cybercrime Simulation Sandbox — Detective)
  - *Platform 9: The 1998 Cold File* (Cold Case Archive — Detective)
- **Custom Mystery Generator:** LangGraph-orchestrated case generation with bounded retry validation (`CaseValidatorAgent`).
- **Interactive 2D Crime Scenes (Phaser.js):** Atmospheric noir rooms with animated lighting/rain, normalized hotspots, and full keyboard-accessible alternatives.
- **3-Panel Interrogation Room:** Streaming SSE typewriter dialogue, per-suspect isolated memory, trust/stress gauges, evidence presentation, contradiction detection, prompt-injection defense, Web Speech API voice input, and TTS playback.
- **Interactive Evidence Board (Cytoscape.js):** Draggable nodes, typed contradiction (red) / support (green) / theory (gold) edges, auto-save persistence, reset layout, and JSON export.
- **Timeline Reconstruction & Detective Notebook:** Chronological event builder with contradiction scan and Markdown field notebook with export.
- **Transparent 100-Point Scoring & Gamification:** Culprit (40), Motive (15), Discovered Required Evidence (20), Reasoning (15), Timeline (10), difficulty XP multipliers (1×–3×), 9 ranks, 12 achievements, idempotent XP awards, and global/weekly/daily leaderboards.
- **Noir Design System & Accessibility:** Cinzel/Playfair Display + Inter + IBM Plex Mono + JetBrains Mono typography, rain ambience synthesizer (Web Audio API), font-size scaling, reduced-motion support, and English / Hindi / Kannada i18n.
- **Security by Design:** Protected `case_solutions` table, JWT verification, resource ownership enforcement, prompt-injection framing, server-side fact-ID validation, undiscovered-evidence blocking, and idempotent accusation submission.

---

## Technology Stack

| Layer | Technologies |
|---|---|
| **Frontend** | Angular 20.1, TypeScript 5.8, Tailwind CSS 3.4, SCSS, Angular Signals, RxJS, Angular Service Worker (PWA), Phaser 3.88, Cytoscape 3.31, Chart.js 4.4, GSAP 3.13, Howler 2.2 |
| **Backend** | Python 3.12, FastAPI, Uvicorn, Pydantic v2, SQLAlchemy 2.x (Async), Alembic, Structlog, HTTPX, PyJWT, bcrypt |
| **AI & Agents** | LangGraph, Google Gen AI SDK (`google-genai`), OpenAI-compatible HTTP provider, Deterministic Mock AI Provider |
| **Database & Cache** | PostgreSQL (Supabase-compatible, `pgvector`-ready) in production; zero-config SQLite (`aiosqlite`) in local dev; Redis with in-memory fallback |
| **Testing & DevOps** | Pytest, Pytest-asyncio, Ruff, Playwright E2E, Docker, Docker Compose, GitHub Actions |

---

## Project Structure

```text
MindCrime AI/
├── frontend/               # Angular 20+ standalone PWA
├── backend/                # FastAPI + SQLAlchemy + LangGraph backend
│   ├── app/
│   │   ├── api/v1/         # REST & SSE endpoints
│   │   ├── agents/         # 12 specialized AI/logic agents
│   │   ├── workflows/      # LangGraph state-machine workflows
│   │   ├── providers/      # mock | gemini | openai provider abstraction
│   │   ├── prompts/        # Versioned prompt templates
│   │   ├── game_engine/    # Rules, scoring, curated mysteries, seeder
│   │   ├── models/         # ORM entities
│   │   ├── schemas/        # Public vs private Pydantic DTOs
│   │   ├── security/       # JWT auth, password hashing, sanitization
│   │   ├── services/       # Business orchestration & serializers
│   │   └── middleware/     # Request ID, security headers, logging
│   ├── migrations/         # Alembic schema migrations
│   └── tests/              # Unit, AI consistency, API & security tests
├── e2e/                    # Playwright browser E2E suite
├── scripts/                # Local dev launcher script
├── .github/workflows/      # CI/CD workflow
├── docker-compose.yml
├── .env.example
├── IMPLEMENTATION_PLAN.md
├── ARCHITECTURE.md
├── DEPLOYMENT.md
└── TASKS.md
```

---

## Quick Start (Local Development — Mock/Demo Mode)

### 1. Backend

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
alembic upgrade head
uvicorn app.main:app --reload --port 8000
```

- API Base: `http://127.0.0.1:8000/api/v1`
- OpenAPI Docs: `http://127.0.0.1:8000/docs`
- Health Check: `http://127.0.0.1:8000/health`

### 2. Frontend

```powershell
cd frontend
npm.cmd install --legacy-peer-deps
npm.cmd start
```

Open **`http://localhost:4200`**, click **Play Demo**, and jump straight into *The Midnight Mansion Mystery*.

### Convenience Script (Windows)

```powershell
.\scripts\start_dev.ps1
```

---

## Switching to Live Google Gemini AI

Copy `.env.example` to `.env` and configure these **backend-only** variables (never expose API keys in frontend code):

```env
AI_PROVIDER=gemini
GEMINI_API_KEY=your_gemini_api_key
GEMINI_CHAT_MODEL=your_configured_fast_gemini_model
GEMINI_CASE_MODEL=your_configured_reasoning_gemini_model
```

For production PostgreSQL/Supabase, set `DATABASE_URL=postgresql+asyncpg://...`, `SUPABASE_JWT_SECRET`, `JWT_ISSUER`, and `JWT_AUDIENCE`.

---

## Running Tests

### Backend (Pytest + Ruff)

```powershell
cd backend
.\.venv\Scripts\pytest.exe -v
.\.venv\Scripts\ruff.exe check app tests
```

### Frontend Production Build & Type Check

```powershell
cd frontend
npm.cmd run build
npm.cmd run typecheck
```

### End-to-End (Playwright)

With both backend (`:8000`) and frontend (`:4200`) running:

```bash
cd e2e
npx playwright test
```

---

## Docker Compose

```bash
cp .env.example .env
docker compose up --build -d
```

Starts `postgres` (`pgvector/pgvector:pg16`), `redis` (`redis:7-alpine`), `backend` (`:8000`), and `frontend` (`:4200`).

---

## Feature Status & Known Limitations

| Feature | Status | Notes |
|---|---|---|
| Core Gameplay Loop (Curated Cases, Briefing, Scene, Evidence, Interrogation, Accusation, Results) | Implemented & Verified | Works offline/zero-key in Mock mode |
| LangGraph Workflows & 12 Agents | Implemented | Uses `mock` by default; switches to `gemini` or `openai` via env |
| Evidence Board (Cytoscape.js), Timeline, Notebook, Contradiction Scan | Implemented | Persisted server-side |
| Guest Mode & Local Email/Password JWT Auth | Implemented | Supabase JWT verification ready via `SUPABASE_JWT_SECRET` |
| Daily Challenge, XP, Ranks, 12 Achievements, Leaderboards | Implemented | Idempotent XP awarding |
| Voice Input / TTS / Rain Ambience / EN-HI-KN i18n / PWA | Implemented | Graceful text fallback when Speech API unsupported |
| Protected Admin Console | Implemented | Requires server-side `role='admin'` |
| Live Gemini Integration Tests | Pending Credentials | Requires `GEMINI_API_KEY` + model env vars |
| Multiplayer Investigation Rooms | Architecture Ready / Disabled | Gated behind `ENABLE_MULTIPLAYER=false` |
| Payments / Subscriptions | Disabled | Gated behind `ENABLE_PAYMENTS=false` |
| Optional AI Image Generation | Disabled | Gated behind `ENABLE_IMAGE_GENERATION=false` |
