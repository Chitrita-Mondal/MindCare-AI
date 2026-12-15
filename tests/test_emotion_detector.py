from nlp.emotion_detector import EmotionDetector

def test_empty_text():
    detector = EmotionDetector()

    result = detector.predict_emotion("")

    assert result["emotion"] == "unknown"
    assert result["confidence"] == 0.0