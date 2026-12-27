from app.config import get_settings
from app.providers.base import BaseAIProvider
from app.providers.gemini_provider import GeminiAIProvider
from app.providers.mock_provider import MockAIProvider
from app.providers.openai_provider import OpenAIProvider


def get_ai_provider() -> BaseAIProvider:
    settings = get_settings()
    if settings.ai_provider == "gemini" and settings.gemini_api_key and settings.gemini_chat_model:
        return GeminiAIProvider(settings)
    if settings.ai_provider == "openai" and settings.openai_api_key and settings.openai_model:
        return OpenAIProvider(settings)
    return MockAIProvider()
