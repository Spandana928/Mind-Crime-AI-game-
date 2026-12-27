# MindCrime AI — Architecture Guide

## 1. High-Level System Diagram

```text
Player (Desktop / Mobile / Tablet / Installable PWA)
                        |
          Angular 20+ Standalone PWA
   (Signals, RxJS, Phaser, Cytoscape, Chart.js,
     GSAP, Howler, Lucide, Service Worker)
                        |
             REST API (/api/v1) + SSE
          (Bearer JWT / Guest Session Token)
                        |
                 FastAPI Backend
      (Security, Rate Limit, Request-ID, Logging)
          |                         |
 Deterministic Game Engine    LangGraph AI Workflows
  - Evidence validation        - Case Generation Workflow
  - Hint quotas                - Interrogation Workflow
  - Timeline separation        - Hint Workflow
  - 100-pt scoring rubric      - Evaluation Workflow
  - Idempotent XP & Ranks            |
  - Achievements & Boards      Configurable AI Providers
          |                    (mock | gemini | openai)
   SQLAlchemy 2.x Async
  (PostgreSQL / Supabase
   + pgvector | SQLite dev)
          |
   Redis Cache & Limiter
  (in-memory fallback dev)
```

## 2. Core Trust & Security Model

1. **Server-Authoritative Truth:**
   - The `case_solutions` table stores `culprit_id`, `motive`, `explanation`, `required_evidence_ids`, `authoritative_timeline`, and `scoring_rubric`.
   - Public serializers (`CaseBriefingOut`, `SuspectPublicOut`, `EvidencePublicOut`, `SessionOut`) strictly exclude private fields.
   - `GET /api/v1/sessions/{session_id}/solution` returns `403 Forbidden` unless the session status is `completed` or `abandoned` and owned by the caller.

2. **Immutable Case Truth:**
   - Once persisted, a case's solution, suspects, evidence, and authoritative timeline are never mutated by gameplay or LLM calls.
   - Interrogation responses cannot alter case facts or force guilt changes.

3. **Character Memory Isolation:**
   - `character_memories`, `character_states`, and `conversations` are strictly scoped by `(session_id, suspect_id)`.
   - Suspect agents only receive their own conversation history, their own `known_facts`, and evidence explicitly presented to them by the player.

4. **LLM Boundary Protection:**
   - Player questions are framed as untrusted dialogue with prompt-injection checks.
   - AI outputs are parsed and validated with Pydantic v2 (`SuspectResponseSchema`).
   - Any referenced or disclosed `fact_id` not authorized for that suspect is stripped server-side before persistence.

5. **Idempotent Progression & Scoring:**
   - Final accusation submission enforces a unique constraint on `accusations.session_id` and transitions `game_sessions.status` inside a transaction.
   - `xp_transactions.idempotency_key` guarantees XP is never double-awarded.

## 3. Backend Module Responsibilities

| Module | Responsibility |
|---|---|
| `app/config/` | Pydantic Settings, environment parsing, feature flags |
| `app/database/` | Async SQLAlchemy engine, session factory, base class |
| `app/models/` | Normalized ORM entities (users, cases, solutions, suspects, evidence, scenes, sessions, memories, boards, accusations, achievements, leaderboards, audit) |
| `app/schemas/` | Strict Pydantic v2 DTOs separating public vs private representations |
| `app/security/` | JWT verification (Supabase + guest tokens), password hashing, RBAC, prompt-injection sanitization |
| `app/middleware/` | Request ID tracking, structured logging, security headers, rate limiting |
| `app/providers/` | `BaseAIProvider`, `MockAIProvider`, `GeminiAIProvider` (`google-genai`), `OpenAIProvider` |
| `app/prompts/` | Versioned, reusable prompt templates (isolated from logic) |
| `app/agents/` | All 12 specialized agents (Case Generator, Case Validator, Game Master, Suspect, Evidence, Memory Manager, Contradiction Detector, Emotion Controller, Hint, Evaluation, Narrator, Asset Director) |
| `app/workflows/` | LangGraph state-machine workflows with bounded retries |
| `app/game_engine/` | Deterministic scoring, XP/rank ladder, achievement unlocks, difficulty rules, curated case seeds |
| `app/services/` | Business orchestration layer called by routers |
| `app/api/v1/` | Versioned FastAPI route handlers + OpenAPI metadata |

## 4. Frontend Feature Modules (Lazy-Loaded)

- `landing/` — Cinematic noir hero, game modes, preview, difficulty table, FAQ
- `authentication/` — Login, Register, Forgot/Reset, Email Verify, Guest Demo
- `dashboard/` — Investigation HQ, Chart.js stats, active case, daily challenge, quick actions
- `case-selection/` — 10 game modes, difficulty matrix, Custom Mystery form
- `case-briefing/` — Confidential animated dossier with objectives & suspect cards
- `crime-scene/` — Phaser.js 2D canvas with normalized hotspots + keyboard drawer
- `interrogation/` — 3-panel interrogation room, SSE streaming dialogue, evidence presentation, voice controls
- `evidence-locker/` — Categorized, searchable, inspectable evidence archive
- `evidence-board/` — Cytoscape.js interactive node/edge graph with auto-save
- `timeline/` — Player chronological timeline reconstruction
- `detective-notebook/` — Persistent autosaving Markdown notes with entity links
- `accusation/` — Final accusation submission with confirmation dialog
- `results/` — Cinematic verdict reveal, score breakdown, actual timeline, XP/achievements
- `leaderboard/` — Global, Weekly, Daily rankings
- `achievements/` — Achievement gallery & progress
- `profile/` — Detective identity, rank progression, account deletion
- `settings/` — Audio mixer, language (EN/HI/KN), accessibility (font size, reduced motion)
- `admin/` — Protected admin metrics & case management console
