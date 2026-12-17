import re

EMOTION_KEYWORDS = {
    "fear": [
        "worried", "worry", "scared", "afraid", "anxious", "nervous",
        "terrified", "panic", "panicking", "frightened", "fear"
    ],
    "sadness": [
        "sad", "lonely", "unhappy", "hopeless", "crying", "cry",
        "depressed", "down", "miserable", "heartbroken", "hurt",
        "empty", "tears"
    ],
    "anger": [
        "angry", "furious", "annoyed", "frustrated", "mad",
        "irritated", "hate", "rage"
    ],
    "joy": [
        "happy", "excited", "glad", "cheerful", "proud", "great",
        "good", "amazing", "wonderful", "fantastic", "awesome",
        "love", "relieved", "grateful", "delighted", "thrilled"
    ],
    "surprise": [
        "surprised", "amazed", "astonished", "shocked",
        "unexpected", "wow"
    ],
    "disgust": [
        "disgusted", "awful", "revolting", "gross", "disgusting",
        "sickening", "horrible"
    ]
}


class TextEvidence:

    def find_evidence(self, text, emotion):

        words = re.findall(r"\b[a-zA-Z']+\b", text.lower())

        keywords = EMOTION_KEYWORDS.get(emotion, [])

        matches = [
            word for word in words
            if word in keywords
        ]

        return {
            "matched_words": list(dict.fromkeys(matches)),
            "evidence_available": bool(matches)
        }