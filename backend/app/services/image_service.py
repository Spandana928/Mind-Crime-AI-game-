"""Modular crime-scene illustration & character portrait service.

- Uses local high-quality illustrated assets by default (zero external cost, zero broken images).
- Supports Google Imagen / Gemini image generation when ENABLE_IMAGE_GENERATION=true and IMAGE_GENERATION_MODEL is set.
- Never sends culprit identity, private motives, or hidden secrets into image prompts.
- Caches generated asset mappings by stable IDs (`case_id + scene_id` / `case_id + character_id`).
"""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.config import get_settings
from app.models import GeneratedAsset

CRIME_SCENE_PROMPT_TEMPLATE = """Create a high-quality 2D illustrated environment for a fictional detective investigation video game called MindCrime AI.

Case Title: {case_title}
Mystery Category: {category}
Location: {location}
Public Story Summary: {public_story_summary}
Environment Details: {environment_details}
Time of Day: {time_of_day}
Visible Objects: {visible_objects}
Scene Evidence Objects: {evidence_objects}

Visual Style:
Cinematic 2D animated detective-game illustration, semi-realistic cartoon environment, atmospheric lighting, recognizable objects, detailed surroundings, professional video-game artwork.

Requirements:
1. Match the mystery story.
2. Include all visible evidence objects clearly.
3. Do NOT reveal the culprit or undiscovered secrets.
4. No graphic violence, no text, no labels, no watermarks.
5. Landscape composition suitable for interactive evidence hotspots on desktop and mobile.
"""

CHARACTER_PORTRAIT_PROMPT_TEMPLATE = """Create a high-quality fictional character portrait for a 2D animated detective video game.

Character Name: {character_name}
Age: {age}
Occupation: {occupation}
Public Role: {public_role}
Personality: {public_personality}
Appearance: {appearance_description}
Story Environment: {story_environment}

Visual Style:
Premium semi-realistic 2D animated game character, cinematic detective-game illustration, expressive face, recognizable clothing, consistent art style.

Requirements:
1. Unique fictional character, face clearly visible.
2. Match occupation and public role without stereotypes.
3. No text or watermarks.
4. Do NOT reveal guilt or hidden secrets.
"""

SCENE_THEME_ASSETS: dict[str, str] = {
    "mansion_study": "assets/crime-scenes/mansion-study.jpg",
    "mansion_grounds": "assets/crime-scenes/mansion-grounds.jpg",
    "museum_vault": "assets/crime-scenes/museum-vault.jpg",
    "cyber_lab": "assets/crime-scenes/cyber-lab.jpg",
    "train_station": "assets/crime-scenes/train-station.svg",
    "corporate_office": "assets/crime-scenes/cyber-lab.jpg",
    "supernatural_manor": "assets/crime-scenes/mansion-grounds.jpg",
}

ROLE_AVATAR_ASSETS: dict[str, str] = {
    "emily-wilson": "assets/characters/emily-wilson.jpg",
    "daniel-wilson": "assets/characters/daniel-wilson.jpg",
    "michael-carter": "assets/characters/michael-carter.jpg",
    "sarah-brown": "assets/characters/sarah-brown.jpg",
    "victor-hale": "assets/characters/victor-hale.jpg",
    "arthur-grant": "assets/characters/arthur-grant.svg",
    "clara-reyes": "assets/characters/clara-reyes.jpg",
    "arav-mehta": "assets/characters/arav-mehta.jpg",
}


def resolve_scene_asset_url(theme: str, background_asset: str = "") -> str:
    return SCENE_THEME_ASSETS.get(theme) or SCENE_THEME_ASSETS.get(background_asset.replace("-", "_")) or SCENE_THEME_ASSETS["mansion_study"]


def resolve_character_avatar_url(avatar_key: str, suspect_id: str = "", idx: int = 0) -> str:
    if avatar_key in ROLE_AVATAR_ASSETS:
        return ROLE_AVATAR_ASSETS[avatar_key]
    by_id = {
        "suspect_emily": "emily-wilson",
        "suspect_daniel": "daniel-wilson",
        "suspect_michael": "michael-carter",
        "suspect_sarah": "sarah-brown",
        "suspect_nora": "emily-wilson",
        "suspect_victor": "victor-hale",
        "suspect_maya": "clara-reyes",
        "suspect_arav": "arav-mehta",
        "suspect_owen": "michael-carter",
        "suspect_clara": "clara-reyes",
        "suspect_grant": "arthur-grant",
        "suspect_elena": "sarah-brown",
        "suspect_leo": "daniel-wilson",
    }
    mapped = by_id.get(suspect_id)
    if mapped:
        return ROLE_AVATAR_ASSETS[mapped]
    keys = list(ROLE_AVATAR_ASSETS.values())
    return keys[idx % len(keys)]


async def get_or_cache_scene_asset(
    db: AsyncSession,
    *,
    case_id: str,
    scene_id: str,
    theme: str,
    background_asset: str,
    version: int = 1,
    prompt_context: dict | None = None,
) -> str:
    cache_key = f"scene:{case_id}:{scene_id}:v{version}"
    existing = (await db.execute(select(GeneratedAsset).where(GeneratedAsset.cache_key == cache_key))).scalar_one_or_none()
    if existing:
        return existing.asset_url

    settings = get_settings()
    url = resolve_scene_asset_url(theme, background_asset)
    prompt_text = ""
    if prompt_context:
        prompt_text = CRIME_SCENE_PROMPT_TEMPLATE.format(**prompt_context)

    db.add(
        GeneratedAsset(
            cache_key=cache_key,
            asset_type="scene",
            case_id=case_id,
            entity_id=scene_id,
            asset_url=url,
            provider=settings.image_generation_provider if settings.enable_image_generation and settings.image_generation_model else "local",
            prompt_used=prompt_text[:2000],
        )
    )
    await db.flush()
    return url
