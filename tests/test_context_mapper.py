from nlp.context_mapper import ContextMapper


def test_academic_context():
    mapper = ContextMapper()

    result = mapper.identify_context(
        "I am worried about my exams and assignments."
    )

    contexts = result["detected_contexts"]

    assert contexts[0]["category"] == "academic_workload"
    assert result["requires_user_confirmation"] is True


def test_other_context():
    mapper = ContextMapper()

    result = mapper.identify_context(
        "I want to take a walk today."
    )

    assert result["detected_contexts"][0]["category"] == "other"