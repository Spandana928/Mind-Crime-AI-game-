"""Google Gemini provider using the official google-genai SDK.

Free-tier guardrails:
- Model identifiers strictly read from environment variables (never hardcoded).
- Reuses one client instance per provider object to keep memory low on Render Free.
- Enforces input length caps, output token caps, global & per-minute limits, timeouts,
  bounded retries with exponential backoff, and TTL response caching.
- Raises AIQuotaExceededError on HTTP 429 / RESOURCE_EXHAUSTED — NEVER auto-switches to paid models.
"""

import asyncio
import json

from app.config import Settings
from app.providers.base import AIProviderError, AIQuotaExceededError, AITimeoutError, BaseAIProvider
from app.utils.cache import ai_cache, rate_limiter
from app.utils.logging import get_logger

logger = get_logger("mindcrime.gemini")

_MAX_PROMPT_CHARS = 16000


def _is_quota_error(exc: Exception) -> bool:
    text = f"{type(exc).__name__} {exc}".lower()
    return any(tok in text for tok in ("429", "resource_exhausted", "quota", "rate limit", "too many requests"))


def _is_transient_error(exc: Exception) -> bool:
    text = f"{type(exc).__name__} {exc}".lower()
    return any(tok in text for tok in ("503", "502", "500", "unavailable", "deadline", "connection", "reset"))


class GeminiAIProvider(BaseAIProvider):
    name = "gemini"

    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        if not settings.gemini_api_key:
            raise ValueError("GEMINI_API_KEY must be set when AI_PROVIDER=gemini.")
        self.chat_model = settings.gemini_chat_model
        self.case_model = settings.gemini_case_model or settings.gemini_chat_model
        if not self.chat_model:
            raise ValueError("GEMINI_CHAT_MODEL must be configured via environment variable.")
        self._client = None

    def _get_client(self):
        if self._client is None:
            from google import genai

            self._client = genai.Client(api_key=self.settings.gemini_api_key)
        return self._client

    def _enforce_global_quota(self) -> None:
        if not rate_limiter.allow("gemini:global:min", self.settings.ai_global_rate_limit_per_minute, window_seconds=60):
            raise AIQuotaExceededError(
                "Live Gemini AI is busy right now (per-minute free-tier limit reached). Please wait a moment or switch to Offline Mode."
            )
        if not rate_limiter.allow("gemini:global:day", self.settings.ai_global_daily_limit, window_seconds=86400):
            raise AIQuotaExceededError(
                "Daily live Gemini AI free-tier quota has been reached. Try again tomorrow or continue in Offline Mode."
            )

    def _trim_inputs(self, system_prompt: str, user_prompt: str) -> tuple[str, str]:
        sys_clean = (system_prompt or "")[:_MAX_PROMPT_CHARS]
        usr_clean = (user_prompt or "")[: max(500, self.settings.max_question_length * 2)]
        return sys_clean, usr_clean

    async def _call_with_guards(
        self,
        *,
        model: str,
        system_prompt: str,
        user_prompt: str,
        json_mode: bool,
        temperature: float,
    ) -> str:
        from google.genai import types

        sys_clean, usr_clean = self._trim_inputs(system_prompt, user_prompt)
        cache_key = ai_cache.make_key("gemini", model, "json" if json_mode else "text", sys_clean, usr_clean)
        cached = ai_cache.get(cache_key)
        if cached is not None:
            return cached

        self._enforce_global_quota()

        client = self._get_client()
        config_kwargs: dict = {
            "system_instruction": sys_clean,
            "max_output_tokens": self.settings.max_output_tokens,
            "temperature": temperature,
        }
        if json_mode:
            config_kwargs["response_mime_type"] = "application/json"

        attempts = max(1, min(self.settings.max_ai_retries, 3))
        last_exc: Exception | None = None

        for attempt in range(1, attempts + 1):
            try:
                response = await asyncio.wait_for(
                    client.aio.models.generate_content(
                        model=model,
                        contents=usr_clean,
                        config=types.GenerateContentConfig(**config_kwargs),
                    ),
                    timeout=self.settings.ai_request_timeout,
                )
                text = (response.text or ("{}" if json_mode else "")).strip()
                ai_cache.set(cache_key, text, ttl_seconds=self.settings.ai_cache_ttl_seconds)
                return text
            except TimeoutError as exc:
                last_exc = exc
                logger.warning("gemini_timeout", model=model, attempt=attempt)
                if attempt >= attempts:
                    raise AITimeoutError("Gemini AI took too long to respond. Please try again or continue offline.") from exc
                await asyncio.sleep(min(2**attempt, 4))
            except Exception as exc:
                last_exc = exc
                if _is_quota_error(exc):
                    logger.warning("gemini_quota_exceeded", model=model)
                    raise AIQuotaExceededError(
                        "Gemini free-tier quota is temporarily exhausted (HTTP 429). Wait briefly or continue in Offline Mode."
                    ) from exc
                if _is_transient_error(exc) and attempt < attempts:
                    logger.warning("gemini_transient_retry", model=model, attempt=attempt)
                    await asyncio.sleep(min(2**attempt, 4))
                    continue
                logger.error("gemini_request_failed", model=model, error=type(exc).__name__)
                raise AIProviderError("Live Gemini AI is temporarily unavailable. Your investigation progress is safe.") from exc

        raise AIProviderError("Live Gemini AI request failed.") from last_exc

    async def generate_json(self, *, system_prompt: str, user_prompt: str, task: str = "chat") -> dict:
        model = self.case_model if task == "case_generation" else self.chat_model
        raw = await self._call_with_guards(
            model=model,
            system_prompt=system_prompt,
            user_prompt=user_prompt,
            json_mode=True,
            temperature=0.6 if task == "chat" else 0.7,
        )
        try:
            return json.loads(raw)
        except json.JSONDecodeError as exc:
            raise AIProviderError("Gemini AI returned malformed structured data. Please retry.") from exc

    async def generate_text(self, *, system_prompt: str, user_prompt: str, task: str = "chat") -> str:
        model = self.case_model if task == "case_generation" else self.chat_model
        return await self._call_with_guards(
            model=model,
            system_prompt=system_prompt,
            user_prompt=user_prompt,
            json_mode=False,
            temperature=0.5,
        )
