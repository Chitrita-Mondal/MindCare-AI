from nlp.text_evidence import TextEvidence


def test_fear_evidence():

    evidence = TextEvidence()

    result = evidence.find_evidence(
        "I am worried and scared about my exams.",
        "fear"
    )

    assert "worried" in result["matched_words"]
    assert "scared" in result["matched_words"]
    assert result["evidence_available"] is True


def test_no_evidence():

    evidence = TextEvidence()

    result = evidence.find_evidence(
        "Today is Monday.",
        "fear"
    )

    assert result["matched_words"] == []
    assert result["evidence_available"] is False