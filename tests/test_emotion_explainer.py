from nlp.emotion_explainer import EmotionExplainer


def test_emotion_explanation():

    explainer = EmotionExplainer()

    prediction = {
        "emotion": "fear",
        "confidence": 0.93
    }

    result = explainer.explain(
        "I am worried about my exams.",
        prediction
    )

    assert result["predicted_emotion"] == "fear"
    assert result["confidence"] == 0.93
    assert "worry or fear" in result["explanation"]
    assert "not a confirmed description" in result["note"]