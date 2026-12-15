class EmotionDetector:

    def __init__(self):
        self.model_name = "Emotion Detection Model"

    def predict_emotion(self, text):
        if not text.strip():
            return {
                "emotion": "unknown",
                "confidence": 0.0
            }

        return {
            "emotion": "pending",
            "confidence": 0.0
        }