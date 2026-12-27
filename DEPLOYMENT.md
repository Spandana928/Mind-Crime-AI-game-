# MindCrime AI — Deployment Guide

## 1. Local Development (Zero Paid Services / Mock Mode)

No external database, Redis server, or LLM API key is required to play and develop locally.

1. Copy `.env.example` to `.env` (optional; defaults already run in `AI_PROVIDER=mock` with SQLite fallback).
2. Run backend (`backend/`):
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   alembic upgrade head
   uvicorn app.main:app --reload --port 8000
   ```
3. Run frontend (`frontend/`):
   ```powershell
   npm.cmd install
   npm.cmd start
   ```
4. Open `http://localhost:4200`. API OpenAPI docs are available at `http://localhost:8000/docs`.

## 2. Switching to Live Google Gemini AI

Set these environment variables in `.env` (backend only — never in frontend files):

```env
AI_PROVIDER=gemini
GEMINI_API_KEY=<your-google-gemini-api-key>
GEMINI_CHAT_MODEL=<current-fast-gemini-model-id>
GEMINI_CASE_MODEL=<current-reasoning-gemini-model-id>
```

> Do not hardcode potentially deprecated model identifiers. Set them explicitly in your deployment environment.

## 3. Production Deployment Architecture

| Component | Recommended Host | Notes |
|---|---|---|
| Frontend PWA | Vercel / Netlify / Cloudflare Pages | Serve `frontend/dist/mindcrime-ai/browser` with SPA fallback rewrites and HTTPS |
| Backend API | Render / Fly.io / Cloud Run | Build from `backend/Dockerfile`, run `alembic upgrade head` on release |
| Database & Auth | Supabase (PostgreSQL + pgvector + Auth) | Set `DATABASE_URL` (`postgresql+asyncpg://...`), `SUPABASE_URL`, `SUPABASE_JWT_SECRET`, `JWT_ISSUER`, `JWT_AUDIENCE` |
| Cache & Rate Limiter | Upstash Redis / Render Redis | Set `REDIS_URL` |

## 4. Docker Compose Deployment

```bash
cp .env.example .env
# Edit .env with strong JWT_SECRET and POSTGRES_PASSWORD
docker compose up --build -d
```

Services started:
- `postgres` (`pgvector/pgvector:pg16`) on `:5432`
- `redis` (`redis:7-alpine`) on `:6379`
- `backend` (FastAPI + Uvicorn) on `:8000` with `/health` check
- `frontend` (Nginx serving built Angular PWA) on `:4200`

## 5. Security Checklist Before Public Launch

- Set `DEBUG=false` and `APP_ENV=production`.
- Replace `JWT_SECRET` with a cryptographically random 32+ byte secret.
- Restrict `CORS_ORIGINS` to your exact HTTPS frontend origin(s).
- Enable Supabase Row-Level Security (RLS) and deny direct client reads on `case_solutions`.
- Enforce HTTPS termination and HSTS at the edge proxy.
- Verify `ENABLE_PAYMENTS=false` and `ENABLE_MULTIPLAYER=false` unless explicitly configured.
