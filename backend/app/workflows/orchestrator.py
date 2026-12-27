"""LangGraph workflows with bounded retries for case generation, interrogation, and evaluation."""

from typing import TypedDict

from langgraph.graph import END, StateGraph

from app.agents import CaseGeneratorAgent, CaseValidatorAgent, EmotionControllerAgent, SuspectAgent
from app.config import get_settings
from app.providers import BaseAIProvider
from app.services.uniqueness_service import check_novelty


class CaseGenState(TypedDict):
    category: str
    difficulty: str
    language: str
    location: str
    theme: str
    time_period: str
    suspect_count: int
    story_preferences: str
    existing_mystery_summaries: list[str]
    existing_story_patterns: list[str]
    existing_fingerprints: list
    rejected_patterns: list[str]
    attempt: int
    max_retries: int
    case_data: dict
    is_valid: bool
    is_unique: bool
    validation_errors: list[str]
    used_fallback: bool


def build_case_generation_graph(provider: BaseAIProvider):
    generator = CaseGeneratorAgent(provider)
    validator = CaseValidatorAgent()

    async def generate_node(state: CaseGenState) -> dict:
        attempt = state.get("attempt", 0) + 1
        data = await generator.generate(
            category=state["category"],
            difficulty=state["difficulty"],
            language=state.get("language", "en"),
            location=state["location"],
            theme=state["theme"],
            time_period=state["time_period"],
            suspect_count=state["suspect_count"],
            story_preferences=state["story_preferences"],
            existing_mystery_summaries=state.get("existing_mystery_summaries", []),
            existing_story_patterns=state.get("existing_story_patterns", []),
            rejected_patterns=state.get("rejected_patterns", []),
            attempt=attempt,
        )
        return {"case_data": data, "attempt": attempt}

    async def validate_node(state: CaseGenState) -> dict:
        valid, errors = validator.validate(state.get("case_data", {}))
        unique = True
        rejected = list(state.get("rejected_patterns", []))
        if valid and state.get("existing_fingerprints"):
            unique, reason = check_novelty(state["case_data"], state["existing_fingerprints"])
            if not unique and reason:
                errors = [*errors, f"Duplicate detected: {reason}"]
                rejected.append(reason)
        return {"is_valid": valid and unique, "is_unique": unique, "validation_errors": errors, "rejected_patterns": rejected}

    def route_after_validate(state: CaseGenState) -> str:
        if state["is_valid"]:
            return "done"
        if state["attempt"] < state["max_retries"]:
            return "retry"
        return "fail"

    graph = StateGraph(CaseGenState)
    graph.add_node("generate", generate_node)
    graph.add_node("validate", validate_node)
    graph.set_entry_point("generate")
    graph.add_edge("generate", "validate")
    graph.add_conditional_edges(
        "validate",
        route_after_validate,
        {"done": END, "retry": "generate", "fail": END},
    )
    return graph.compile()


class InterrogationState(TypedDict):
    suspect: dict
    question: str
    evidence_item: dict | None
    character_state: dict
    conversation_history: list[dict]
    language: str
    ai_response: dict
    updated_state: dict


def build_interrogation_graph(provider: BaseAIProvider):
    suspect_agent = SuspectAgent(provider)

    async def generate_dialogue_node(state: InterrogationState) -> dict:
        resp = await suspect_agent.respond(
            suspect=state["suspect"],
            question=state["question"],
            evidence_item=state.get("evidence_item"),
            character_state=state["character_state"],
            conversation_history=state["conversation_history"],
            language=state.get("language", "en"),
        )
        return {"ai_response": resp.model_dump()}

    async def update_emotion_node(state: InterrogationState) -> dict:
        resp = state["ai_response"]
        updated = EmotionControllerAgent.update_state(
            state["character_state"],
            trust_delta=resp.get("trust_delta", 0),
            stress_delta=resp.get("stress_delta", 0),
            emotion=resp.get("emotion", "guarded"),
            expression=resp.get("expression", "neutral"),
        )
        return {"updated_state": updated}

    graph = StateGraph(InterrogationState)
    graph.add_node("generate_dialogue", generate_dialogue_node)
    graph.add_node("update_emotion", update_emotion_node)
    graph.set_entry_point("generate_dialogue")
    graph.add_edge("generate_dialogue", "update_emotion")
    graph.add_edge("update_emotion", END)
    return graph.compile()


async def run_case_generation_workflow(provider: BaseAIProvider, params: dict) -> dict:
    settings = get_settings()
    compiled = build_case_generation_graph(provider)
    result = await compiled.ainvoke(
        {
            **params,
            "existing_mystery_summaries": params.get("existing_mystery_summaries", []),
            "existing_story_patterns": params.get("existing_story_patterns", []),
            "existing_fingerprints": params.get("existing_fingerprints", []),
            "rejected_patterns": [],
            "attempt": 0,
            "max_retries": max(1, settings.max_mystery_generation_retries),
            "case_data": {},
            "is_valid": False,
            "is_unique": True,
            "validation_errors": [],
            "used_fallback": False,
        }
    )
    if not result.get("is_valid"):
        raise ValueError(
            "Could not create a completely unique valid mystery after retries: "
            + "; ".join(result.get("validation_errors", [])[-2:])
        )
    return result["case_data"]


async def run_interrogation_workflow(provider: BaseAIProvider, params: dict) -> tuple[dict, dict]:
    compiled = build_interrogation_graph(provider)
    result = await compiled.ainvoke(
        {
            **params,
            "ai_response": {},
            "updated_state": params["character_state"],
        }
    )
    return result["ai_response"], result["updated_state"]
