from flask import Blueprint, request, jsonify

from nlp.emotion_reflection import EmotionReflection
from nlp.context_mapper import ContextMapper
from nlp.emotion_feedback import EmotionFeedback
from nlp.context_feedback import ContextFeedback
from nlp.crisis_detector import detect_crisis, support_response
from nlp.coping_tips import get_coping_tips
from nlp.feeling_detector import FeelingDetector

ai_bp = Blueprint("ai", __name__)

reflection = EmotionReflection()
context_mapper = ContextMapper()
feeling_detector = FeelingDetector()

emotion_feedback = EmotionFeedback()
context_feedback = ContextFeedback()


@ai_bp.route("/analyze", methods=["POST"])
def analyze():

    data = request.get_json(silent=True) or {}
    text = data.get("text", "")

    if not isinstance(text, str) or not text.strip():
        return jsonify({"error": "Valid text is required"}), 400

    crisis_result = detect_crisis(text)

    emotion_result = reflection.analyze(text)
    context_result = context_mapper.identify_context(text)
    feelings = feeling_detector.detect(text)

    feeling_keys = [f["feeling"] for f in feelings]

    # Hopelessness shows the support box, even without crisis words
    if not crisis_result.get("crisis") and "hopelessness" in feeling_keys:
        crisis_result = support_response()

    emotion = emotion_result.get("prediction", {}).get("emotion")
    categories = [
        c["category"] for c in context_result.get("detected_contexts", [])
    ]

    return jsonify({
        "emotion_analysis": emotion_result,
        "context_analysis": context_result,
        "feelings": feelings,
        "crisis": crisis_result,
        "coping_tips": get_coping_tips(emotion, categories, feeling_keys)
    })


@ai_bp.route("/feedback", methods=["POST"])
def feedback():

    data = request.get_json(silent=True) or {}

    emotion_result = emotion_feedback.process_feedback(
        data.get("predicted_emotion"),
        data.get("user_reported_emotion")
    )

    context_result = context_feedback.process_feedback(
        data.get("ai_detected_contexts", []),
        data.get("user_confirmed_contexts", [])
    )

    return jsonify({
        "emotion_feedback": emotion_result,
        "context_feedback": context_result
    })