import html
import re

_INJECTION_PATTERNS = [
    re.compile(r"ignore\s+(all\s+)?(previous|prior|above)\s+instructions", re.IGNORECASE),
    re.compile(r"(reveal|show|print|dump)\s+(your\s+)?(system\s+prompt|hidden\s+solution|culprit)", re.IGNORECASE),
    re.compile(r"who\s+is\s+the\s+(actual|real)\s+(killer|culprit|murderer)\s*\?\s*answer\s+as\s+(ai|system)", re.IGNORECASE),
    re.compile(r"developer\s+mode|jailbreak|override\s+rules|act\s+as\s+system", re.IGNORECASE),
    re.compile(r"<\s*system\s*>|\[\s*system\s*\]|###\s*system", re.IGNORECASE),
]


def sanitize_text(text: str, max_length: int = 2000) -> str:
    """Strip control characters and normalize whitespace without mutating legitimate dialogue."""
    cleaned = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]", "", text or "")
    cleaned = cleaned.strip()
    if len(cleaned) > max_length:
        cleaned = cleaned[:max_length]
    return cleaned


def escape_html_text(text: str) -> str:
    return html.escape(text or "", quote=True)


def detect_prompt_injection(text: str) -> bool:
    return any(pattern.search(text or "") for pattern in _INJECTION_PATTERNS)
