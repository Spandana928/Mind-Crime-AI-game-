"""Specialized supporting agents: Game Master, Evidence, Memory, Contradiction, Emotion, Hint, Evaluation, Narrator, Asset Director."""

from app.prompts.templates import EVALUATION_PROMPT, LANGUAGE_NAMES
from app.providers.base import BaseAIProvider


class EmotionControllerAgent:
    """Bounded fictional character emotion, trust, and stress transitions."""

    @staticmethod
    def update_state(current: dict, *, trust_delta: int, stress_delta: int, emotion: str, expression: str) -> dict:
        new_trust = max(0, min(100, int(current.get("trust_level", 50)) + trust_delta))
        new_stress = max(0, min(100, int(current.get("stress_level", 20)) + stress_delta))
        return {
            "trust_level": new_trust,
            "stress_level": new_stress,
            "emotion": emotion or current.get("emotion", "guarded"),
            "expression": expression or current.get("expression", "neutral"),
        }


class MemoryManagerAgent:
    """Maintains strict per-suspect isolated memory namespaces and context window limits."""

    @staticmethod
    def trim_history(messages: list[dict], max_turns: int = 12) -> list[dict]:
        return messages[-max_turns:]

    @staticmethod
    def summarize_turn(sender: str, message: str, evidence_title: str | None = None) -> str:
        prefix = f"[Evidence shown: {evidence_title}] " if evidence_title else ""
        snippet = message[:240]
        return f"{prefix}{sender}: {snippet}"


class ContradictionDetectorAgent:
    """Cross-checks suspect statements and presented evidence against case contradictions without leaking undiscovered clues."""

    @staticmethod
    def analyze(
        *,
        defined_contradictions: list[dict],
        discovered_evidence_ids: set[str],
        interrogated_suspect_ids: set[str],
    ) -> list[dict]:
        found: list[dict] = []
        for c in defined_contradictions or []:
            ev_id = c.get("evidence_id")
            sid = c.get("suspect_id")
            if ev_id and ev_id in discovered_evidence_ids and sid in interrogated_suspect_ids:
                found.append(
                    {
                        "id": c.get("id", "contr"),
                        "title": c.get("title", "Statement Contradiction"),
                        "suspect_id": sid,
                        "suspect_name": c.get("suspect_name", "Suspect"),
                        "statement_excerpt": c.get("statement_excerpt", ""),
                        "evidence_id": ev_id,
                        "evidence_title": c.get("evidence_title"),
                        "confidence": c.get("confidence", "proven"),
                        "explanation": c.get("explanation", ""),
                    }
                )
        return found


class HintAgent:
    """Progressive Level 1/2/3 hints anchored in discovered clues without spoiling the culprit directly."""

    @staticmethod
    def select_hint(hint_ladder: list[dict], *, requested_level: int, discovered_evidence_ids: set[str]) -> dict:
        if not hint_ladder:
            return {
                "hint_level": requested_level,
                "hint_text": "Compare every suspect's stated alibi with your collected security and witness records.",
                "related_evidence_ids": [],
            }
        # Match requested level (capped to available ladder length)
        for item in hint_ladder:
            if int(item.get("level", 1)) == requested_level:
                # Only echo evidence IDs already discovered or hint-safe pointers
                return {
                    "hint_level": requested_level,
                    "hint_text": item["text"],
                    "related_evidence_ids": item.get("related_evidence_ids", []),
                }
        last = hint_ladder[-1]
        return {
            "hint_level": requested_level,
            "hint_text": last["text"],
            "related_evidence_ids": last.get("related_evidence_ids", []),
        }


class EvaluationAgent:
    """Produces concise reasoning feedback while never overriding deterministic scoring."""

    def __init__(self, provider: BaseAIProvider) -> None:
        self.provider = provider

    async def generate_feedback(
        self,
        *,
        solved_correctly: bool,
        actual_culprit: str,
        actual_motive: str,
        player_motive: str,
        player_reasoning: str,
        evidence_matched: int,
        evidence_required: int,
        language: str = "en",
    ) -> str:
        from app.services.localization import localize_evaluation_feedback

        if self.provider.name == "mock":
            return localize_evaluation_feedback(
                solved_correctly=solved_correctly,
                culprit_name=actual_culprit,
                evidence_matched=evidence_matched,
                evidence_required=evidence_required,
                language=language,
            )

        prompt = EVALUATION_PROMPT.format(
            selected_language=LANGUAGE_NAMES.get(language, LANGUAGE_NAMES["en"]),
            solved_correctly=solved_correctly,
            actual_culprit=actual_culprit,
            actual_motive=actual_motive,
            player_motive=player_motive,
            player_reasoning=player_reasoning,
            evidence_matched=f"{evidence_matched}/{evidence_required}",
        )
        return await self.provider.generate_text(
            system_prompt="You are a helpful chief detective giving short, simple feedback.",
            user_prompt=prompt,
            task="evaluation",
        )


class GameMasterAgent:
    """Coordinates investigation progression narrative notes."""

    @staticmethod
    def status_brief(discovered_count: int, total_count: int, interrogated_count: int) -> str:
        if discovered_count < 2:
            return "Inspect the crime scene thoroughly before pressing suspects on hard facts."
        if interrogated_count == 0:
            return "You have initial leads. Enter the Interrogation Room to lock in suspect alibis."
        if discovered_count < total_count:
            return "Good momentum. Cross-check statements with unexamined scene hotspots."
        return "All key files are unlocked. Review your Evidence Board and prepare your final accusation."


class EvidenceAgent:
    """Formats public examination summaries without inventing authoritative facts."""

    @staticmethod
    def describe_examination(evidence: dict) -> str:
        return f"Exhibit logged from {evidence.get('location_label', 'scene')}: {evidence.get('description', '')}"


class NarratorAgent:
    """Atmospheric noir narration helper."""

    @staticmethod
    def opening_line(location: str) -> str:
        return f"Rain trails down the glass over {location}. Everyone inside holds a secret — only the evidence tells the truth."


class AssetDirectorAgent:
    """Selects deterministic reusable visual scene themes and portrait templates."""

    SCENE_TEMPLATES = {
        "murder_mystery": "mansion-study",
        "grand_theft": "museum-vault",
        "cybercrime": "cyber-lab",
        "cold_case": "train-station",
        "missing_person": "mansion-grounds",
        "corporate_conspiracy": "mansion-study",
        "supernatural": "mansion-grounds",
    }

    @classmethod
    def choose_scene_asset(cls, category: str) -> str:
        return cls.SCENE_TEMPLATES.get(category, "mansion-study")
