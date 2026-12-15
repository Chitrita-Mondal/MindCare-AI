from nlp.emotion_feedback import EmotionFeedback


def test_matching_feedback():
    feedback = EmotionFeedback()

    result = feedback.process_feedback("joy", "joy")

    assert result["status"] == "confirmed"


def test_corrected_feedback():
    feedback = EmotionFeedback()

    result = feedback.process_feedback("fear", "sadness")

    assert result["status"] == "corrected"
    assert result["predicted_emotion"] == "fear"
    assert result["user_reported_emotion"] == "sadness"