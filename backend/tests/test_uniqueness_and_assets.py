import pytest

from app.models import CaseFingerprint
from app.services.uniqueness_service import build_fingerprint, check_novelty


@pytest.mark.asyncio
async def test_duplicate_detection_rejects_exact_and_renamed_copies():
    original = {
        "title": "The Mansion Mystery",
        "briefing": "Robert was found dead in the mansion study. Michael lied about leaving at 9:30 PM.",
        "location": "Wilson House",
        "category": "murder_mystery",
        "suspects": [
            {"id": "s1", "relationship_to_victim": "Partner"},
            {"id": "s2", "relationship_to_victim": "Wife"},
            {"id": "s3", "relationship_to_victim": "Son"},
        ],
        "evidence": [{"category": "security_record"}, {"category": "document"}],
        "solution": {"culprit_id": "s1", "motive": "Hide missing company money and prevent firing"},
    }
    fp_obj = CaseFingerprint(case_id="case_orig", **build_fingerprint(original))

    # Exact duplicate rejected
    ok, reason = check_novelty(original, [fp_obj])
    assert not ok
    assert reason

    # Same structure with only names changed rejected
    renamed = {
        **original,
        "title": "The Mansion Mystery",
        "briefing": "John was found dead in the mansion study. David lied about leaving at 9:30 PM.",
    }
    ok2, _ = check_novelty(renamed, [fp_obj])
    assert not ok2

    # Genuinely different case accepted
    distinct = {
        "title": "The Harbor Coin Theft",
        "briefing": "A rare gold coin vanished from the museum vault room after a short power cut.",
        "location": "Harbor Museum",
        "category": "grand_theft",
        "suspects": [
            {"id": "a1", "relationship_to_victim": "Engineer"},
            {"id": "a2", "relationship_to_victim": "Guard"},
            {"id": "a3", "relationship_to_victim": "Curator"},
        ],
        "evidence": [{"category": "physical_object"}, {"category": "witness_statement"}],
        "solution": {"culprit_id": "a1", "motive": "Paying off an overdue house mortgage"},
    }
    ok3, err3 = check_novelty(distinct, [fp_obj])
    assert ok3, f"Expected unique case to pass, got: {err3}"


@pytest.mark.asyncio
async def test_consecutive_generated_cases_are_unique_and_have_illustrated_assets(client):
    guest = (await client.post("/api/v1/auth/guest", json={"username": "Det Unique"})).json()
    headers = {"Authorization": f"Bearer {guest['access_token']}"}

    c1 = (await client.post("/api/v1/cases/generate", json={"category": "murder_mystery", "difficulty": "detective", "language": "en"}, headers=headers)).json()
    c2 = (await client.post("/api/v1/cases/generate", json={"category": "grand_theft", "difficulty": "detective", "language": "en"}, headers=headers)).json()
    c3 = (await client.post("/api/v1/cases/generate", json={"category": "cybercrime", "difficulty": "detective", "language": "en"}, headers=headers)).json()

    assert len({c1["id"], c2["id"], c3["id"]}) == 3
    assert len({c1["title"], c2["title"], c3["title"]}) == 3

    # Every suspect has a distinct asset portrait path (not broken plain slug)
    for c in (c1, c2, c3):
        avatars = [s["avatar_url"] for s in c["suspects"]]
        assert all(a.startswith("assets/characters/") for a in avatars)
        assert len(set(avatars)) == len(avatars)

    # Curated Mansion briefing also returns resolved illustrated portraits
    b = (await client.get("/api/v1/cases/case_midnight_mansion/briefing")).json()
    assert all(s["avatar_url"].startswith("assets/characters/") for s in b["suspects"])
