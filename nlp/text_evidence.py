import re

EMOTION_KEYWORDS = {
    "fear": ["worried", "scared", "afraid", "anxious", "nervous"],
    "sadness": ["sad", "lonely", "unhappy", "hopeless", "crying"],
    "anger": ["angry", "furious", "annoyed", "frustrated"],
    "joy": ["happy", "excited", "glad", "cheerful", "proud"],
    "surprise": ["surprised", "amazed", "astonished"],
    "disgust": ["disgusted", "awful", "revolting"]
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