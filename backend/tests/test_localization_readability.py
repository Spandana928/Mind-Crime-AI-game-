import pytest

from app.agents import CaseValidatorAgent
from app.providers.mock_provider import MockAIProvider
from app.workflows import run_case_generation_workflow


def _contains_devanagari(text: str) -> bool:
    return any("\u0900" <= ch <= "\u097f" for ch in text)


def _contains_kannada(text: str) -> bool:
    return any("\u0c80" <= ch <= "\u0cff" for ch in text)


@pytest.mark.asyncio
async def test_complete_multilingual_case_and_mid_investigation_switch(client):
    guest = (await client.post("/api/v1/auth/guest", json={"username": "Det Locale", "preferred_language": "en"})).json()
    headers = {"Authorization": f"Bearer {guest['access_token']}"}

    # 1. Start in English
    b_en = (await client.get("/api/v1/cases/case_midnight_mansion/briefing?lang=en")).json()
    assert b_en["title"] == "The Mansion Mystery"
    assert "deceased individual" not in b_en["briefing"].lower()
    assert "financial discrepancies" not in b_en["briefing"].lower()
    assert len(b_en["briefing"].split()) <= 150
    assert "culprit_id" not in str(b_en).lower()

    # 2. Hindi & Kannada briefings
    b_hi = (await client.get("/api/v1/cases/case_midnight_mansion/briefing?lang=hi")).json()
    assert _contains_devanagari(b_hi["title"])
    assert _contains_devanagari(b_hi["briefing"])
    assert _contains_devanagari(b_hi["suspects"][0]["occupation"])
    assert "culprit_id" not in str(b_hi).lower()

    b_kn = (await client.get("/api/v1/cases/case_midnight_mansion/briefing?lang=kn")).json()
    assert _contains_kannada(b_kn["title"])
    assert _contains_kannada(b_kn["briefing"])
    assert _contains_kannada(b_kn["suspects"][0]["occupation"])
    assert "culprit_id" not in str(b_kn).lower()

    # 3. Start session in English, collect clue, ask English question
    sess = (await client.post("/api/v1/sessions", json={"case_id": "case_midnight_mansion", "difficulty": "detective", "language": "en"}, headers=headers)).json()
    sid = sess["id"]
    await client.post(f"/api/v1/sessions/{sid}/evidence/discover", json={"evidence_id": "ev_cufflink"}, headers=headers)
    q1 = (await client.post(f"/api/v1/sessions/{sid}/interrogations", json={"suspect_id": "suspect_michael", "question": "Where were you?"}, headers=headers)).json()
    assert "9:30" in q1["suspect_message"]["message"]

    # 4. Switch active session to Kannada WITHOUT restarting
    sw_kn = (await client.patch(f"/api/v1/sessions/{sid}/language", json={"language": "kn"}, headers=headers)).json()
    assert sw_kn["id"] == sid
    assert sw_kn["discovered_evidence_count"] == 3  # 2 initial + cufflink preserved!
    assert _contains_kannada(sw_kn["case_title"])

    # Previous conversation translated into Kannada, player question preserved
    conv_kn = (await client.get(f"/api/v1/sessions/{sid}/conversations/suspect_michael?lang=kn", headers=headers)).json()
    assert conv_kn[0]["message"] == "Where were you?"
    assert _contains_kannada(conv_kn[1]["message"])

    # New question typed in English -> suspect replies in Kannada
    q_kn = (await client.post(f"/api/v1/sessions/{sid}/interrogations?lang=kn", json={"suspect_id": "suspect_michael", "question": "Did you argue about money?"}, headers=headers)).json()
    assert _contains_kannada(q_kn["suspect_message"]["message"])

    # Scenes, evidence, hints translated to Kannada
    scenes_kn = (await client.get(f"/api/v1/sessions/{sid}/scenes?lang=kn", headers=headers)).json()
    assert _contains_kannada(scenes_kn[0]["title"])
    assert _contains_kannada(scenes_kn[0]["hotspots"][0]["label"])

    ev_kn = (await client.get(f"/api/v1/sessions/{sid}/evidence?lang=kn", headers=headers)).json()
    assert any(_contains_kannada(e["title"]) for e in ev_kn)

    hint_kn = (await client.post(f"/api/v1/sessions/{sid}/hints?lang=kn", json={}, headers=headers)).json()
    assert _contains_kannada(hint_kn["hint_text"])

    # 5. Switch to Hindi and verify conversation + achievements
    await client.patch(f"/api/v1/sessions/{sid}/language", json={"language": "hi"}, headers=headers)
    conv_hi = (await client.get(f"/api/v1/sessions/{sid}/conversations/suspect_michael?lang=hi", headers=headers)).json()
    assert _contains_devanagari(conv_hi[1]["message"])

    ach_hi = (await client.get("/api/v1/users/me/achievements?lang=hi", headers=headers)).json()
    assert _contains_devanagari(ach_hi[0]["title"])

    # 6. Switch back to English -> progress intact, original culprit/verdict works identically
    await client.patch(f"/api/v1/sessions/{sid}/language", json={"language": "en"}, headers=headers)
    res_kn = (
        await client.post(
            f"/api/v1/sessions/{sid}/accusation?lang=kn",
            json={
                "accused_suspect_id": "suspect_michael",
                "motive": "Hide missing money",
                "evidence_ids": ["ev_security_log", "ev_cufflink"],
                "reasoning": "The East Gate log and cufflink prove Michael returned.",
                "reconstructed_summary": "Returned at 10:14 PM",
                "confidence": 90,
            },
            headers=headers,
        )
    ).json()
    assert res_kn["solved_correctly"] is True
    assert res_kn["actual_culprit"]["id"] == "suspect_michael"
    assert _contains_kannada(res_kn["actual_motive"])
    assert _contains_kannada(res_kn["reasoning_feedback"])


@pytest.mark.asyncio
async def test_generated_cases_use_simple_names_and_selected_language():
    provider = MockAIProvider()
    validator = CaseValidatorAgent()

    for lang in ("en", "hi", "kn"):
        for diff in ("rookie", "detective", "expert", "legendary"):
            case = await run_case_generation_workflow(
                provider,
                {
                    "category": "corporate_conspiracy",
                    "difficulty": diff,
                    "language": lang,
                    "location": "",
                    "theme": "",
                    "time_period": "Present Day",
                    "suspect_count": 4,
                    "story_preferences": "",
                },
            )
            valid, errors = validator.validate(case)
            assert valid, f"Invalid generated case ({lang}/{diff}): {errors}"
            names = [s["name"] for s in case["suspects"]]
            assert len(set(names)) == len(names), "Character names must be distinct"
            assert all(len(n.split()) == 1 for n in names), f"Expected simple short names, got {names}"
            if lang == "hi":
                assert _contains_devanagari(case["briefing"])
            elif lang == "kn":
                assert _contains_kannada(case["briefing"])
            else:
                assert len(case["briefing"].split()) <= 150
