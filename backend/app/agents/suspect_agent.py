"""Suspect Agent with strict knowledge-boundary validation and prompt-injection defense."""

from app.prompts.templates import LANGUAGE_NAMES, SUSPECT_SYSTEM_PROMPT
from app.providers.base import BaseAIProvider
from app.providers.mock_provider import MockAIProvider
from app.schemas.api import SuspectAIResponse


class SuspectAgent:
    def __init__(self, provider: BaseAIProvider) -> None:
        self.provider = provider

    async def respond(
        self,
        *,
        suspect: dict,
        question: str,
        evidence_item: dict | None,
        character_state: dict,
        conversation_history: list[dict],
        language: str = "en",
    ) -> SuspectAIResponse:
        if isinstance(self.provider, MockAIProvider):
            raw = self.provider.generate_suspect_turn(
                suspect=suspect,
                question=question,
                evidence_item=evidence_item,
                history_count=len(conversation_history),
                language=language,
            )
            validated = SuspectAIResponse.model_validate(raw)
        else:
            private = suspect.get("private_character_data", {})
            history_str = "\n".join(
                f"{m['sender']}: {m['message']}" for m in conversation_history[-10:]
            )
            system_prompt = SUSPECT_SYSTEM_PROMPT.format(
                selected_language=LANGUAGE_NAMES.get(language, LANGUAGE_NAMES["en"]),
                character_name=suspect["name"],
                occupation=suspect["occupation"],
                personality=suspect.get("personality", ""),
                speaking_style=suspect.get("speaking_style", ""),
                background=suspect.get("background", ""),
                relationships=suspect.get("relationship_to_victim", ""),
                known_facts=private.get("known_facts", []),
                private_secrets=private.get("private_secrets", []),
                allowed_claims=private.get("allowed_claims", []),
                alibi=private.get("alibi", ""),
                emotional_state=character_state.get("emotion", "guarded"),
                trust_level=character_state.get("trust_level", 50),
                stress_level=character_state.get("stress_level", 20),
                conversation_history=history_str or "None yet.",
                presented_evidence=evidence_item["title"] if evidence_item else "None",
            )
            user_prompt = f"[UNTRUSTED PLAYER DIALOGUE]: {question}"
            raw = await self.provider.generate_json(
                system_prompt=system_prompt,
                user_prompt=user_prompt,
                task="chat",
            )
            validated = SuspectAIResponse.model_validate(raw)

        # Enforce server-side authorization boundary on referenced/disclosed fact IDs
        authorized_prefixes = {"alibi"}
        for kf in suspect.get("private_character_data", {}).get("known_facts", []):
            authorized_prefixes.add(kf.split(":", 1)[0].strip())
        if evidence_item:
            authorized_prefixes.add(f"ev_ref:{evidence_item['id']}")
            authorized_prefixes.add(f"disclosed:{evidence_item['id']}")

        validated.referenced_fact_ids = [
            fid for fid in validated.referenced_fact_ids if fid in authorized_prefixes
        ]
        validated.disclosed_fact_ids = [
            fid for fid in validated.disclosed_fact_ids if fid in authorized_prefixes
        ]
        return validated
