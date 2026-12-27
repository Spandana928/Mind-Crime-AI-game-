"""Case Generator Agent."""

from app.prompts.templates import CASE_GENERATOR_PROMPT, LANGUAGE_NAMES
from app.providers.base import BaseAIProvider


class CaseGeneratorAgent:
    def __init__(self, provider: BaseAIProvider) -> None:
        self.provider = provider

    async def generate(
        self,
        *,
        category: str,
        difficulty: str,
        language: str = "en",
        location: str,
        theme: str,
        time_period: str,
        suspect_count: int,
        story_preferences: str,
        existing_mystery_summaries: list[str] | None = None,
        existing_story_patterns: list[str] | None = None,
        rejected_patterns: list[str] | None = None,
        attempt: int = 1,
    ) -> dict:
        lang = language if language in LANGUAGE_NAMES else "en"
        system_prompt = CASE_GENERATOR_PROMPT.format(
            selected_language=LANGUAGE_NAMES[lang],
            category=category,
            difficulty=difficulty,
            location=location or "City Location",
            theme=theme or "Mystery",
            time_period=time_period or "Present Day",
            suspect_count=suspect_count,
            story_preferences=story_preferences or "Simple clear clues and fair red herrings.",
            existing_mystery_summaries="; ".join(existing_mystery_summaries or []) or "None yet.",
            existing_story_patterns="; ".join(existing_story_patterns or []) or "None yet.",
            rejected_patterns="; ".join(rejected_patterns or []) or "None.",
        )
        user_prompt = (
            f"category={category}; difficulty={difficulty}; language={lang}; location={location}; "
            f"theme={theme}; time_period={time_period}; suspect_count={suspect_count}; "
            f"attempt={attempt}; prefs={story_preferences}"
        )
        data = await self.provider.generate_json(
            system_prompt=system_prompt,
            user_prompt=user_prompt,
            task="case_generation",
        )
        data["is_mock_generated"] = self.provider.name == "mock"
        return data
