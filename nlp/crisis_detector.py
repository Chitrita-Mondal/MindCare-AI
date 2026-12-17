import re

CRISIS_PATTERNS = [
    r"\bkill (myself|my self)\b",
    r"\bend (it all|my life|everything)\b",
    r"\bwant to die\b",
    r"\bwanna die\b",
    r"\bsuicid(e|al)\b",
    r"\bno reason to live\b",
    r"\bbetter off (dead|without me)\b",
    r"\bhurt myself\b",
    r"\bharm myself\b",
    r"\bcut myself\b",
    r"\bself[- ]?harm\b",
    r"\bdon'?t want to (live|be alive|exist)\b",
    r"\bcan'?t go on\b",
    r"\bgive up on (life|everything)\b",
    r"\btake my own life\b",
]

_compiled = [re.compile(p, re.IGNORECASE) for p in CRISIS_PATTERNS]

HELPLINES = [
    {"name": "Tele-MANAS (India, 24x7)", "number": "14416"},
    {"name": "KIRAN Mental Health Helpline (India)", "number": "1800-599-0019"},
    {"name": "Emergency services", "number": "112"},
]

CRISIS_MESSAGE = (
    "It sounds like you may be going through something very painful. "
    "You don't have to face this alone. Please consider talking to someone "
    "you trust or contacting a helpline right now."
)

SUPPORT_MESSAGE = (
    "It sounds like things feel really heavy right now. "
    "These feelings can change, and you don't have to carry them alone. "
    "Talking to someone you trust, or to a helpline, can help."
)


def detect_crisis(text):
    if not text:
        return {"crisis": False}

    text = text.replace("\u2019", "'")

    for pattern in _compiled:
        if pattern.search(text):
            return {
                "crisis": True,
                "message": CRISIS_MESSAGE,
                "helplines": HELPLINES,
            }

    return {"crisis": False}


def support_response():
    # Softer version, shown when hopelessness is detected
    return {
        "crisis": True,
        "message": SUPPORT_MESSAGE,
        "helplines": HELPLINES,
    }