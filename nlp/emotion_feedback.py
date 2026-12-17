class EmotionFeedback:

    ALLOWED_EMOTIONS = {
        "joy", "sadness", "anger", "fear", "surprise", "disgust", "neutral",
        "stress_anxiety", "loneliness", "overwhelm_burnout",
        "low_self_esteem", "hopelessness",
    }

    def process_feedback(self, predicted_emotion, user_emotion):

        if user_emotion not in self.ALLOWED_EMOTIONS:
            return {
                "status": "invalid",
                "message": "The selected emotion is not recognised."
            }

        if predicted_emotion == user_emotion:
            return {
                "status": "confirmed",
                "message": "Your selected emotion matches the AI prediction."
            }

        return {
            "status": "corrected",
            "predicted_emotion": predicted_emotion,
            "user_reported_emotion": user_emotion,
            "message": "Your correction has been noted. Your reported emotion is kept separate from the AI prediction."
        }