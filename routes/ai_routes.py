from flask import Blueprint, request, jsonify

from nlp.emotion_reflection import EmotionReflection
from nlp.context_mapper import ContextMapper
from nlp.emotion_feedback import EmotionFeedback
from nlp.context_feedback import ContextFeedback

ai_bp = Blueprint("ai", __name__)

reflection = EmotionReflection()
context_mapper = ContextMapper()

emotion_feedback = EmotionFeedback()
context_feedback = ContextFeedback()


@ai_bp.route("/analyze", methods=["POST"])
def analyze():

    data = request.get_json(silent=True) or {}
    text = data.get("text", "")

    if not isinstance(text, str) or not text.strip():
        return jsonify({"error": "Valid text is required"}), 400

    emotion_result = reflection.analyze(text)
    context_result = context_mapper.identify_context(text)

    return jsonify({
        "emotion_analysis": emotion_result,
        "context_analysis": context_result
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