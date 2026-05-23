import re

CRISIS_PHRASES = [
    r"\bsuicide\b", r"\bsuicidal\b",
    r"\bself[- ]?harm\b", r"\bself[- ]?hurt\b",
    r"\bhurt myself\b", r"\bkill myself\b",
    r"\bend my life\b", r"\btake my life\b",
    r"\bwant to die\b", r"\bwish i was dead\b",
    r"\bno reason to live\b", r"\bhopeless\b",
    r"\bcut myself\b", r"\boverdose\b",
]

CRISIS_RESOURCES = [
    {"name": "iCall (India)",              "number": "9152987821",  "available": "Mon–Sat, 8am–10pm"},
    {"name": "Vandrevala Foundation",      "number": "1860-2662-345","available": "24/7"},
    {"name": "NIMHANS Helpline",           "number": "080-46110007", "available": "24/7"},
    {"name": "Snehi",                      "number": "044-24640050", "available": "24/7"},
    {"name": "Crisis Text Line (Global)",  "number": "Text HOME to 741741", "available": "24/7"},
]


def is_crisis(text: str) -> bool:
    """Return True if the message contains crisis-related language."""
    text_lower = text.lower()
    return any(re.search(pattern, text_lower) for pattern in CRISIS_PHRASES)


def get_crisis_resources() -> list[dict]:
    return CRISIS_RESOURCES
