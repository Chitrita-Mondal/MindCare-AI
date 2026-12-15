class EmotionFeedback:

    def process_feedback(self, predicted_emotion, user_emotion):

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