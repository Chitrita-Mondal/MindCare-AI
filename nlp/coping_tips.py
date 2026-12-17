EMOTION_TIPS = {
    "sadness": [
        "Talk to a friend or family member you trust, even for 5 minutes.",
        "Write down what is on your mind without judging it.",
        "Step outside for a short walk and some fresh air.",
    ],
    "anger": [
        "Pause and take 5 slow breaths: in for 4 seconds, out for 6.",
        "Step away from the situation for a few minutes before responding.",
    ],
    "fear": [
        "Try grounding: name 5 things you see, 4 you hear, 3 you can touch.",
        "Break the worry into one small step you can do today.",
    ],
    "disgust": [
        "Take a short break from whatever is bothering you.",
        "Talk through what upset you with someone you trust.",
    ],
    "surprise": [
        "Give yourself a moment to process before deciding anything.",
    ],
    "joy": [
        "Notice what made today good and write it down.",
        "Share the good feeling with someone you care about.",
    ],
    "neutral": [
        "A quick check-in is a healthy habit. Try a minute of quiet.",
    ],
}

FEELING_TIPS = {
    "stress_anxiety": [
        "Try slow breathing: in for 4 seconds, out for 6, five times.",
        "Write your worries down, then pick just one to act on today.",
    ],
    "loneliness": [
        "Send a short message to one person, even just to say hello.",
        "Join a club, study group or campus activity that fits your interests.",
    ],
    "overwhelm_burnout": [
        "List everything on your mind, then choose only the top 3 for today.",
        "Take a real break: rest, water, a walk, away from screens.",
    ],
    "low_self_esteem": [
        "Write down three things you did well this week, however small.",
        "Try talking to yourself the way you would talk to a good friend.",
    ],
    "hopelessness": [
        "Please reach out to someone you trust today, or a helpline.",
        "Feelings like this can change. Focus only on getting through today.",
    ],
}

CONTEXT_TIPS = {
    "academic_workload": "Split your work into small tasks and plan short study blocks with breaks.",
    "career_uncertainty": "Talk to a mentor or your placement cell. Uncertainty is normal at this stage.",
    "personal_concerns": "Share your worries with someone you trust. You don't have to carry them alone.",
    "social_relationships": "Reach out to one person you feel comfortable with, even with a short message.",
    "sleep_daily_routine": "Try a fixed sleep time and keep your phone away 30 minutes before bed.",
}


def get_coping_tips(emotion, categories, feelings=None):
    feelings = feelings or []
    tips = []

    # Student-specific feelings come first
    for feeling in feelings[:2]:
        tips.extend(FEELING_TIPS.get(feeling, [])[:2])

    emotion_count = 1 if feelings else 2
    tips.extend(EMOTION_TIPS.get(emotion, [])[:emotion_count])

    for category in categories:
        if category in CONTEXT_TIPS:
            tips.append(CONTEXT_TIPS[category])

    unique_tips = list(dict.fromkeys(tips))
    return unique_tips[:6]