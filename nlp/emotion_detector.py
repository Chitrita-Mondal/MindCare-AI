import emoji
from transformers import pipeline


class EmotionDetector:

    def __init__(self):
        self.classifier = pipeline(
            "text-classification",
            model="j-hartmann/emotion-english-distilroberta-base",
            top_k=None
        )

    def prepare_text(self, text):
        # Converts emojis to words so the model can understand them
        text = emoji.demojize(text, delimiters=(" ", " "))
        return text.replace("_", " ").strip()

    def predict_emotion(self, text):

        if not text or not text.strip():
            return {
                "emotion": "unknown",
                "confidence": 0.0,
                "top_emotions": []
            }

        text = self.prepare_text(text)

        results = self.classifier(text)[0]

        sorted_results = sorted(
            results,
            key=lambda item: item["score"],
            reverse=True
        )

        best_result = sorted_results[0]

        top_emotions = [
            {
                "emotion": item["label"],
                "confidence": round(item["score"], 4)
            }
            for item in sorted_results[:3]
        ]

        return {
            "emotion": best_result["label"],
            "confidence": round(best_result["score"], 4),
            "top_emotions": top_emotions
        }