from nlp.emotion_detector import EmotionDetector
from nlp.emotion_explainer import EmotionExplainer
from nlp.text_evidence import TextEvidence


class EmotionReflection:

    def __init__(self):
        self.detector = EmotionDetector()
        self.explainer = EmotionExplainer()
        self.evidence = TextEvidence()

    def analyze(self, text):

        prediction = self.detector.predict_emotion(text)

        explanation = self.explainer.explain(
            text, prediction
        )

        evidence = self.evidence.find_evidence(
            text, prediction["emotion"]
        )

        return {
            "prediction": prediction,
            "explanation": explanation,
            "evidence": evidence
        }