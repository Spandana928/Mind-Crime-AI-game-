import pytest

from app.agents import CaseValidatorAgent
from app.game_engine.curated_cases import CURATED_CASES
from app.game_engine.scoring import calculate_score
from app.providers.mock_provider import MockAIProvider
from app.workflows import run_case_generation_workflow


def test_all_curated_cases_pass_validator():
    validator = CaseValidatorAgent()
    for case in CURATED_CASES:
        valid, errors = validator.validate(case)
        assert valid, f"Curated case {case['id']} invalid: {errors}"


@pytest.mark.asyncio
async def test_mock_case_generation_workflow_produces_valid_solvable_case():
    provider = MockAIProvider()
    case = await run_case_generation_workflow(
        provider,
        {
            "category": "corporate_conspiracy",
            "difficulty": "detective",
            "location": "Apex Tower",
            "theme": "Boardroom Betrayal",
            "time_period": "Present Day",
            "suspect_count": 4,
            "story_preferences": "Strong physical proof",
        },
    )
    validator = CaseValidatorAgent()
    valid, errors = validator.validate(case)
    assert valid, f"Generated case invalid: {errors}"
    assert case["is_mock_generated"] is True


def test_scoring_system_full_and_partial_credit():
    perfect = calculate_score(
        accused_suspect_id="suspect_michael",
        culprit_id="suspect_michael",
        player_motive="Preventing termination and hiding $2.8M offshore embezzlement",
        actual_motive="Preventing termination and exposing $2.84M in offshore transfers",
        motive_keywords=["offshore", "termination", "audit", "embezzlement"],
        submitted_evidence_ids=["ev_security_log", "ev_termination_letter", "ev_cufflink", "ev_audit_ledger", "ev_whiskey_glass"],
        discovered_evidence_ids={"ev_security_log", "ev_termination_letter", "ev_cufflink", "ev_audit_ledger", "ev_whiskey_glass"},
        required_evidence_ids=["ev_security_log", "ev_termination_letter", "ev_cufflink", "ev_audit_ledger", "ev_whiskey_glass"],
        reasoning_text="Michael lied about leaving at 9:30 PM. The East Gate security log and cufflink with sedative residue prove he returned.",
        reconstructed_summary="Michael returned at 10:14 PM and laced the whiskey.",
        player_timeline_events=[
            {"event_time": "9:31 PM", "event_description": "Michael leaves main gate"},
            {"event_time": "10:14 PM", "event_description": "Michael re-enters east gate"},
            {"event_time": "10:25 PM", "event_description": "Argument and whiskey dosed"},
            {"event_time": "10:42 PM", "event_description": "Cufflink snags latch"},
            {"event_time": "11:15 PM", "event_description": "Sarah discovers Robert"},
        ],
        authoritative_timeline=[
            {"time": "9:31 PM", "event": "Michael leaves main gate"},
            {"time": "10:14 PM", "event": "Michael re-enters east gate"},
        ],
        hints_used=0,
        difficulty="detective",
    )
    assert perfect["culprit_score"] == 40
    assert perfect["motive_score"] == 15
    assert perfect["evidence_score"] == 20
    assert perfect["final_score"] >= 95
    assert perfect["detective_grade"] == "Master Detective"
    assert perfect["base_xp"] == round(perfect["final_score"] * 1.5)

    # Undiscovered evidence must NEVER earn points
    cheated = calculate_score(
        accused_suspect_id="suspect_michael",
        culprit_id="suspect_michael",
        player_motive="unknown",
        actual_motive="offshore embezzlement",
        motive_keywords=["offshore"],
        submitted_evidence_ids=["ev_security_log", "ev_cufflink"],
        discovered_evidence_ids=set(),
        required_evidence_ids=["ev_security_log", "ev_cufflink"],
        reasoning_text="short",
        reconstructed_summary="",
        player_timeline_events=[],
        authoritative_timeline=[],
        hints_used=3,
        difficulty="detective",
    )
    assert cheated["evidence_score"] == 0
    assert cheated["hint_penalty"] == 12
