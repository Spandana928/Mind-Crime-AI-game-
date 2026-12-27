from fastapi import APIRouter

from app.api.v1 import cases, leaderboards, sessions, users

api_router = APIRouter()
api_router.include_router(users.router)
api_router.include_router(cases.router)
api_router.include_router(sessions.router)
api_router.include_router(leaderboards.router)
