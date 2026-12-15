class ContextFeedback:

    def process_feedback(self, detected_contexts, user_contexts):

        return {
            "ai_detected_contexts": detected_contexts,
            "user_confirmed_contexts": user_contexts,
            "status": "confirmed" if detected_contexts == user_contexts else "corrected"
        }