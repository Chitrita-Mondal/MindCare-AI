CONTEXT_KEYWORDS = {
    "academic_workload": [
        "exam", "assignment", "homework",
        "study", "deadline", "marks", "project"
    ],

    "career_uncertainty": [
        "career", "job", "future",
        "placement", "interview", "career choice"
    ],

    "personal_concerns": [
        "family", "personal", "money",
        "parents", "financial"
    ],

    "social_relationships": [
        "friend", "relationship", "lonely",
        "classmate", "breakup"
    ],

    "sleep_daily_routine": [
        "sleep", "tired", "insomnia",
        "routine", "exhausted", "wake up"
    ]
}


class ContextMapper:

    def identify_context(self, text):

        text = text.lower()

        detected = []

        for category, keywords in CONTEXT_KEYWORDS.items():

            matched = [
                word for word in keywords
                if word in text
            ]

            if matched:
                detected.append({
                    "category": category,
                    "matched_keywords": matched
                })

        if not detected:
            detected.append({
                "category": "other",
                "matched_keywords": []
            })

        return {
            "detected_contexts": detected,
            "requires_user_confirmation": True
        }