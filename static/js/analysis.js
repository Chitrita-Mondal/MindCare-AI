// MindCare AI - Emotion and Context Analysis

let latestAnalysis = null;

const EMOTION_EMOJIS = {
    joy: "😊", sadness: "😢", anger: "😠", fear: "😨",
    surprise: "😲", disgust: "🤢", neutral: "😐", unknown: "🤔"
};

function formatCategory(name) {
    if (name === "other") return "No specific everyday pressure detected";
    return name.replace(/_/g, " ").replace(/^\w/, c => c.toUpperCase());
}


// Emoji picker inserts into the text box
document.querySelectorAll(".emoji-btn").forEach(btn => {
    btn.addEventListener("click", () => {
        const box = document.getElementById("journalText");
        box.value += btn.dataset.emoji;
        box.focus();
    });
});


// Get CSRF token
async function getAnalysisCsrfToken() {
    const response = await fetch("/api/auth/csrf-token", {
        credentials: "same-origin"
    });

    if (!response.ok) {
        throw new Error("Unable to obtain security token.");
    }

    const data = await response.json();
    return data.csrf_token;
}


// Display analysis results
function displayAnalysis(data) {
    const emotionAnalysis = data.emotion_analysis || {};
    const contextAnalysis = data.context_analysis || {};
    const prediction = emotionAnalysis.prediction || {};
    const evidence = emotionAnalysis.evidence || {};
    const feelings = data.feelings || [];

    // Support / crisis box
    const crisisBox = document.getElementById("crisisBox");
    const crisis = data.crisis || {};
    crisisBox.hidden = !crisis.crisis;

    if (crisis.crisis) {
        document.getElementById("crisisMessage").textContent = crisis.message;
        const helpList = document.getElementById("crisisHelplines");
        helpList.innerHTML = "";
        (crisis.helplines || []).forEach(h => {
            const li = document.createElement("li");
            const link = document.createElement("a");
            link.href = "tel:" + h.number.replace(/[^0-9+]/g, "");
            link.textContent = h.number;
            li.append(h.name + ": ", link);
            helpList.appendChild(li);
        });
        crisisBox.scrollIntoView({ behavior: "smooth" });
    }

    // Emotion with emoji
    const emotion = prediction.emotion || "unknown";
    document.getElementById("emotionResult").textContent =
        `${EMOTION_EMOJIS[emotion] || ""} ${emotion}`.trim();

    // Top 3 emotions instead of one overconfident number
    const top = prediction.top_emotions || [];
    document.getElementById("confidenceResult").textContent =
        top.length
            ? "Top matches: " + top.map(t =>
                `${EMOTION_EMOJIS[t.emotion] || ""} ${t.emotion} ${(t.confidence * 100).toFixed(0)}%`
              ).join(" · ")
            : "";

    // Other feelings (stress, loneliness, etc.)
    const feelingsList = document.getElementById("feelingsResult");
    feelingsList.innerHTML = "";

    if (feelings.length === 0) {
        const li = document.createElement("li");
        li.textContent = "No additional feelings detected.";
        feelingsList.appendChild(li);
    } else {
        feelings.forEach(f => {
            const li = document.createElement("li");
            li.className = "feeling-item";

            const title = document.createElement("strong");
            title.textContent = `${f.emoji} ${f.label}`;

            const detail = document.createElement("span");
            detail.textContent = f.explanation;

            li.append(title, detail);
            feelingsList.appendChild(li);
        });
    }

    const explanationData = emotionAnalysis.explanation || {};
    document.getElementById("explanationResult").textContent =
        explanationData.explanation || "No explanation available.";

    // Contexts
    const contextList = document.getElementById("contextResult");
    contextList.innerHTML = "";
    const contexts = contextAnalysis.detected_contexts || [];
    contexts.forEach(context => {
        const item = document.createElement("li");
        const name = typeof context === "string" ? context : context.category;
        item.textContent = formatCategory(name || "other");
        contextList.appendChild(item);
    });

    // Coping tips
    const tipsList = document.getElementById("tipsResult");
    tipsList.innerHTML = "";
    (data.coping_tips || []).forEach(tip => {
        const li = document.createElement("li");
        li.textContent = tip;
        tipsList.appendChild(li);
    });

    // Evidence words: model emotion words + other feeling words
    const feelingWords = feelings.flatMap(f => f.matched_words || []);
    const allWords = Array.from(new Set([
        ...(evidence.matched_words || []),
        ...feelingWords
    ]));

    document.getElementById("evidenceResult").textContent =
        allWords.length > 0
            ? allWords.join(", ")
            : "No specific evidence words identified.";

    document.getElementById("resultSection").hidden = false;
}


// Submit analysis
const analysisForm = document.getElementById("analysisForm");

if (analysisForm) {
    analysisForm.addEventListener("submit", async function (event) {
        event.preventDefault();

        const message = document.getElementById("analysisMessage");
        const text = document.getElementById("journalText").value.trim();

        if (!text) {
            message.textContent = "Please enter some text first.";
            return;
        }

        message.textContent = "Analysing your reflection...";

        try {
            const csrfToken = await getAnalysisCsrfToken();

            const response = await fetch("/api/ai/analyze", {
                method: "POST",
                credentials: "same-origin",
                headers: {
                    "Content-Type": "application/json",
                    "X-CSRFToken": csrfToken
                },
                body: JSON.stringify({ text: text })
            });

            const data = await response.json();

            if (!response.ok) {
                throw new Error(data.error || "Analysis failed.");
            }

            latestAnalysis = data;
            displayAnalysis(data);

            message.textContent = "Your reflection is ready.";

        } catch (error) {
            message.textContent = error.message;
        }
    });
}


// Submit user feedback
const feedbackButton = document.getElementById("feedbackBtn");

if (feedbackButton) {
    feedbackButton.addEventListener("click", async function () {

        const message = document.getElementById("feedbackMessage");
        const reportedEmotion =
            document.getElementById("reportedEmotion").value;

        if (!latestAnalysis) {
            message.textContent = "Please complete an analysis first.";
            return;
        }

        if (!reportedEmotion) {
            message.textContent = "Please select an emotion.";
            return;
        }

        message.textContent = "Submitting feedback...";

        try {
            const csrfToken = await getAnalysisCsrfToken();

            const detectedContexts =
                latestAnalysis.context_analysis?.detected_contexts || [];

            const contextNames = detectedContexts.map(context =>
                typeof context === "string"
                    ? context
                    : context.category
            ).filter(Boolean);

            const prediction =
                latestAnalysis.emotion_analysis?.prediction || {};

            const response = await fetch("/api/ai/feedback", {
                method: "POST",
                credentials: "same-origin",
                headers: {
                    "Content-Type": "application/json",
                    "X-CSRFToken": csrfToken
                },
                body: JSON.stringify({
                    predicted_emotion: prediction.emotion,
                    user_reported_emotion: reportedEmotion,
                    ai_detected_contexts: contextNames,
                    user_confirmed_contexts: []
                })
            });

            const data = await response.json();

            if (!response.ok) {
                throw new Error(data.error || "Feedback submission failed.");
            }

            message.textContent = "Thank you. Your feedback was received.";

        } catch (error) {
            message.textContent = error.message;
        }
    });
}