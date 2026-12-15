from nlp.context_feedback import ContextFeedback


def test_context_confirmation():
    feedback = ContextFeedback()

    result = feedback.process_feedback(
        ["academic_workload"],
        ["academic_workload"]
    )

    assert result["status"] == "confirmed"


def test_context_correction():
    feedback = ContextFeedback()

    result = feedback.process_feedback(
        ["academic_workload"],
        ["career_uncertainty"]
    )

    assert result["status"] == "corrected"