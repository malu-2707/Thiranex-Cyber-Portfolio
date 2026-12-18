
const emailInput = document.getElementById("emailInput");
const analyzeBtn = document.getElementById("analyzeBtn");
const clearBtn = document.getElementById("clearBtn");

const charCount = document.getElementById("charCount");
const loading = document.getElementById("loading");
const result = document.getElementById("result");
const errorMessage = document.getElementById("errorMessage");

const resultTitle = document.getElementById("resultTitle");
const resultDescription = document.getElementById("resultDescription");
const resultIcon = document.getElementById("resultIcon");
const confidenceValue = document.getElementById("confidenceValue");
const confidenceBar = document.getElementById("confidenceBar");

// Character counter
emailInput.addEventListener("input", () => {
    charCount.textContent = `${emailInput.value.length} characters`;
});

// Clear email
clearBtn.addEventListener("click", () => {
    emailInput.value = "";
    charCount.textContent = "0 characters";
    result.classList.add("hidden");
    errorMessage.classList.add("hidden");
    confidenceBar.style.width = "0%";
});

// Analyze email
analyzeBtn.addEventListener("click", async () => {
    const email = emailInput.value.trim();

    result.classList.add("hidden");
    errorMessage.classList.add("hidden");

    if (!email) {
        errorMessage.textContent = "Please enter email content before analyzing.";
        errorMessage.classList.remove("hidden");
        return;
    }

    if (email.length > 50000) {
        errorMessage.textContent = "Email content exceeds the 50,000 character limit.";
        errorMessage.classList.remove("hidden");
        return;
    }

    analyzeBtn.disabled = true;
    loading.classList.remove("hidden");

    try {
        const response = await fetch("/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ email: email })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Unable to analyze email.");
        }

        result.classList.remove("hidden", "phishing", "legitimate");
        result.classList.add(data.status);

        resultTitle.textContent = data.result;
        confidenceValue.textContent = `${data.confidence}%`;
        confidenceBar.style.width = `${data.confidence}%`;

        if (data.status === "phishing") {
            resultIcon.textContent = "⚠️";
            resultDescription.textContent =
                "Suspicious patterns detected. Treat this email with caution.";
        } else {
            resultIcon.textContent = "✓";
            resultDescription.textContent =
                "The model classified this email as legitimate. Still verify unexpected links and attachments.";
        }

    } catch (error) {
        errorMessage.textContent = error.message;
        errorMessage.classList.remove("hidden");
    } finally {
        loading.classList.add("hidden");
        analyzeBtn.disabled = false;
    }
});
