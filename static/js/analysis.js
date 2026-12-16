
// MindCare AI - Emotion and Context Analysis

let latestAnalysis = null;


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

    document.getElementById("emotionResult").textContent =
        prediction.emotion || "Not available";

    document.getElementById("confidenceResult").textContent =
        typeof prediction.confidence === "number"
            ? `Confidence: ${(prediction.confidence * 100).toFixed(1)}%`
            : "";

    const explanationData = emotionAnalysis.explanation || {};

    document.getElementById("explanationResult").textContent =
        explanationData.explanation || "No explanation available.";

    const contextList = document.getElementById("contextResult");
    contextList.innerHTML = "";

    const contexts = contextAnalysis.detected_contexts || [];

    if (contexts.length === 0) {
        const item = document.createElement("li");
        item.textContent = "No specific context detected.";
        contextList.appendChild(item);
    } else {
        contexts.forEach(context => {
            const item = document.createElement("li");

            item.textContent =
                typeof context === "string"
                    ? context
                    : context.category || "Possible context";

            contextList.appendChild(item);
        });
    }

    const matchedWords = evidence.matched_words || [];

    document.getElementById("evidenceResult").textContent =
        matchedWords.length > 0
            ? matchedWords.join(", ")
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
