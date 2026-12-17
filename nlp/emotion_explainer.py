class EmotionExplainer:

    EXPLANATIONS = {
        "joy": "Your message contains language associated with positive feelings.",
        "sadness": "Your message contains language associated with sadness.",
        "anger": "Your message contains language associated with anger or frustration.",
        "fear": "Your message contains language associated with worry or fear.",
        "surprise": "Your message contains language associated with surprise.",
        "disgust": "Your message contains language associated with disgust.",
        "neutral": "Your message does not show a strong signal for another emotion.",
    }

    def explain(self, text, prediction):

        emotion = prediction.get("emotion", "unknown")
        confidence = prediction.get("confidence", 0.0)

        explanation = self.EXPLANATIONS.get(
            emotion,
            "The model could not provide a clear explanation."
        )

        top = prediction.get("top_emotions", [])

        if len(top) > 1 and confidence < 0.6:
            explanation += (
                " It also picked up some signs of "
                + top[1]["emotion"] + "."
            )

        return {
            "predicted_emotion": emotion,
            "confidence": confidence,
            "explanation": explanation,
            "note": "This is an AI prediction, not a confirmed description of your feelings."
        }