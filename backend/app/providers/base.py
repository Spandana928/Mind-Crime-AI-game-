"""Configurable AI provider interface and shared free-tier guardrail exceptions."""

from abc import ABC, abstractmethod


class AIProviderError(RuntimeError):
    """Base error for live AI provider failures."""


class AIQuotaExceededError(AIProviderError):
    """Raised when provider free-tier quota or HTTP 429 rate limit is hit."""


class AITimeoutError(AIProviderError):
    """Raised when an AI request exceeds the configured timeout."""


class BaseAIProvider(ABC):
    name: str = "base"

    @abstractmethod
    async def generate_json(self, *, system_prompt: str, user_prompt: str, task: str = "chat") -> dict:
        """Return a parsed JSON dict from the configured provider."""

    @abstractmethod
    async def generate_text(self, *, system_prompt: str, user_prompt: str, task: str = "chat") -> str:
        """Return concise text from the configured provider."""
