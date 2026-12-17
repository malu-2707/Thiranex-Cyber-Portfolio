
const passwordInput = document.getElementById("password");
const analyzeButton = document.getElementById("analyzeButton");
const generateButton = document.getElementById("generateButton");
const toggleButton = document.getElementById("togglePassword");

const strengthElement = document.getElementById("strength");
const scoreElement = document.getElementById("score");
const checksList = document.getElementById("checksList");
const suggestionsList = document.getElementById("suggestionsList");

toggleButton.addEventListener("click", () => {
    const isHidden = passwordInput.type === "password";

    passwordInput.type = isHidden ? "text" : "password";
    toggleButton.textContent = isHidden ? "Hide" : "Show";
});

analyzeButton.addEventListener("click", analyzePassword);

async function analyzePassword() {
    const password = passwordInput.value;

    if (!password) {
        alert("Please enter a password.");
        return;
    }

    analyzeButton.disabled = true;
    analyzeButton.textContent = "Analyzing...";

    try {
        const response = await fetch("/analyze", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ password })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Analysis failed.");
        }

        displayResults(data);

    } catch (error) {
        alert(error.message);
    } finally {
        analyzeButton.disabled = false;
        analyzeButton.textContent = "Analyze Password";
    }
}

function displayResults(data) {
    strengthElement.textContent = data.strength;
    scoreElement.textContent = `Score: ${data.score}/6`;

    checksList.replaceChildren();
    suggestionsList.replaceChildren();

    data.checks.forEach(check => {
        const item = document.createElement("li");

        item.textContent =
            `${check.passed ? "✓" : "✗"} ${check.name}`;

        item.className = check.passed ? "passed" : "failed";
        checksList.appendChild(item);
    });

    if (data.suggestions.length === 0) {
        const item = document.createElement("li");
        item.textContent = "Good job! All basic requirements are met.";
        suggestionsList.appendChild(item);
    } else {
        data.suggestions.forEach(suggestion => {
            const item = document.createElement("li");
            item.textContent = suggestion;
            suggestionsList.appendChild(item);
        });
    }
}

generateButton.addEventListener("click", generatePassword);

async function generatePassword() {
    try {
        const response = await fetch("/generate");
        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Password generation failed.");
        }

        passwordInput.value = data.password;
        passwordInput.type = "text";
        toggleButton.textContent = "Hide";

        await analyzePassword();

    } catch (error) {
        alert(error.message);
    }
}
