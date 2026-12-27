"""Google Gemini provider using the official google-genai SDK.

Model identifiers are strictly read from environment variables (never hardcoded).
"""

import json

from app.config import Settings
from app.providers.base import BaseAIProvider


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

    async def generate_json(self, *, system_prompt: str, user_prompt: str, task: str = "chat") -> dict:
        from google import genai
        from google.genai import types

        model = self.case_model if task == "case_generation" else self.chat_model
        client = genai.Client(api_key=self.settings.gemini_api_key)
        response = await client.aio.models.generate_content(
            model=model,
            contents=user_prompt,
            config=types.GenerateContentConfig(
                system_instruction=system_prompt,
                response_mime_type="application/json",
                max_output_tokens=self.settings.max_output_tokens,
                temperature=0.6 if task == "chat" else 0.7,
            ),
        )
        raw = response.text or "{}"
        return json.loads(raw)

    async def generate_text(self, *, system_prompt: str, user_prompt: str, task: str = "chat") -> str:
        from google import genai
        from google.genai import types

        model = self.case_model if task == "case_generation" else self.chat_model
        client = genai.Client(api_key=self.settings.gemini_api_key)
        response = await client.aio.models.generate_content(
            model=model,
            contents=user_prompt,
            config=types.GenerateContentConfig(
                system_instruction=system_prompt,
                max_output_tokens=self.settings.max_output_tokens,
                temperature=0.5,
            ),
        )
        return (response.text or "").strip()
