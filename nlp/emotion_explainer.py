class EmotionExplainer:

    def explain(self, text, prediction):

        emotion = prediction["emotion"]
        confidence = prediction["confidence"]

        explanations = {
            "joy": "Your message contains language associated with positive feelings.",
            "sadness": "Your message contains language associated with sadness.",
            "anger": "Your message contains language associated with anger or frustration.",
            "fear": "Your message contains language associated with worry or fear.",
            "surprise": "Your message contains language associated with surprise.",
            "disgust": "Your message contains language associated with disgust.",
            "neutral": "Your message does not show a strong signal for another emotion."
        }

        return {
            "predicted_emotion": emotion,
            "confidence": confidence,
            "explanation": explanations.get(
                emotion,
                "The model could not provide a clear explanation."
            ),
            "note": "This is an AI prediction, not a confirmed description of your feelings."
        }