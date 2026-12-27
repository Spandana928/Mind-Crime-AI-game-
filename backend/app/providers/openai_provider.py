"""Optional OpenAI-compatible HTTP provider."""

import json

import httpx

from app.config import Settings
from app.providers.base import BaseAIProvider


class OpenAIProvider(BaseAIProvider):
    name = "openai"

    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        if not settings.openai_api_key or not settings.openai_model:
            raise ValueError("OPENAI_API_KEY and OPENAI_MODEL must be set when AI_PROVIDER=openai.")

    async def _post(self, system_prompt: str, user_prompt: str, json_mode: bool) -> str:
        payload: dict = {
            "model": self.settings.openai_model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            "max_tokens": self.settings.max_output_tokens,
        }
        if json_mode:
            payload["response_format"] = {"type": "json_object"}
        url = f"{self.settings.openai_base_url.rstrip('/')}/chat/completions"
        headers = {"Authorization": f"Bearer {self.settings.openai_api_key}"}
        async with httpx.AsyncClient(timeout=self.settings.ai_request_timeout) as client:
            resp = await client.post(url, json=payload, headers=headers)
            resp.raise_for_status()
            data = resp.json()
            return data["choices"][0]["message"]["content"]

    async def generate_json(self, *, system_prompt: str, user_prompt: str, task: str = "chat") -> dict:
        raw = await self._post(system_prompt, user_prompt, json_mode=True)
        return json.loads(raw)

    async def generate_text(self, *, system_prompt: str, user_prompt: str, task: str = "chat") -> str:
        return (await self._post(system_prompt, user_prompt, json_mode=False)).strip()
