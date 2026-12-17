import re

FEELINGS = {
    "stress_anxiety": {
        "label": "Stress / Anxiety",
        "emoji": "😰",
        "explanation": "Your message mentions pressure, worry or tension.",
        "keywords": [
            "stressed", "stress", "stressful", "anxious", "anxiety",
            "panic", "panicking", "overthinking", "tense", "restless",
            "pressure", "on edge", "can't relax", "nervous",
            "freaking out", "heart racing", "worried sick",
        ],
    },
    "loneliness": {
        "label": "Loneliness",
        "emoji": "🥺",
        "explanation": "Your message suggests feeling alone or disconnected from others.",
        "keywords": [
            "lonely", "loneliness", "alone", "no friends", "isolated",
            "homesick", "left out", "nobody understands",
            "no one to talk", "invisible", "by myself", "excluded",
            "ignored",
        ],
    },
    "overwhelm_burnout": {
        "label": "Overwhelm / Burnout",
        "emoji": "😵",
        "explanation": "Your message suggests you may be carrying too much or running low on energy.",
        "keywords": [
            "overwhelmed", "burnout", "burnt out", "burned out",
            "exhausted", "drained", "too much", "can't cope",
            "can't handle", "falling behind", "no energy", "worn out",
            "fed up",
        ],
    },
    "low_self_esteem": {
        "label": "Low self-esteem",
        "emoji": "😞",
        "explanation": "Your message includes harsh thoughts about yourself.",
        "keywords": [
            "not good enough", "worthless", "useless", "failure",
            "i hate myself", "stupid", "loser", "compare myself",
            "everyone is better", "no confidence", "insecure",
            "not smart enough", "can't do anything right",
        ],
    },
    "hopelessness": {
        "label": "Hopelessness",
        "emoji": "🌧️",
        "explanation": "Your message suggests feeling that things will not improve.",
        "keywords": [
            "hopeless", "no point", "pointless", "no way out",
            "nothing will change", "nothing matters", "give up",
            "no future", "no hope", "what's the point",
            "empty inside",
        ],
    },
}


def _compile(keyword):
    return re.compile(r"\b" + re.escape(keyword) + r"\b")


_PATTERNS = {
    key: [(kw, _compile(kw)) for kw in info["keywords"]]
    for key, info in FEELINGS.items()
}


class FeelingDetector:

    def detect(self, text):
        if not text or not text.strip():
            return []

        text = text.lower().replace("\u2019", "'")

        found = []

        for key, patterns in _PATTERNS.items():
            matched = [kw for kw, pattern in patterns if pattern.search(text)]

            if matched:
                info = FEELINGS[key]
                found.append({
                    "feeling": key,
                    "label": info["label"],
                    "emoji": info["emoji"],
                    "explanation": info["explanation"],
                    "matched_words": matched,
                })

        return found