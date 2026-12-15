from unittest.mock import patch
from nlp.emotion_reflection import EmotionReflection


def test_emotion_reflection():

    with patch(
        "nlp.emotion_reflection.EmotionDetector.predict_emotion"
    ) as mock_predict:

        mock_predict.return_value = {
            "emotion": "fear",
            "confidence": 0.93,
            "top_emotions": [
                {"emotion": "fear", "confidence": 0.93},
                {"emotion": "sadness", "confidence": 0.04},
                {"emotion": "neutral", "confidence": 0.03}
            ]
        }

        reflection = EmotionReflection()

        result = reflection.analyze(
            "I am worried about my exams."
        )

        assert result["prediction"]["emotion"] == "fear"
        assert result["evidence"]["evidence_available"] is True
        assert "worried" in result["evidence"]["matched_words"]