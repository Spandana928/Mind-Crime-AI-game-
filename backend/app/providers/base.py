"""Configurable AI provider interface."""

from abc import ABC, abstractmethod


class BaseAIProvider(ABC):
    name: str = "base"

    @abstractmethod
    async def generate_json(self, *, system_prompt: str, user_prompt: str, task: str = "chat") -> dict:
        """Return a parsed JSON dict from the configured provider."""

    @abstractmethod
    async def generate_text(self, *, system_prompt: str, user_prompt: str, task: str = "chat") -> str:
        """Return concise text from the configured provider."""
