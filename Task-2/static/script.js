
document.addEventListener("DOMContentLoaded", () => {
    const form = document.querySelector("form");
    const button = document.querySelector("button[type='submit']");
    const input = document.querySelector("#target");

    if (!form || !button || !input) return;

    form.addEventListener("submit", () => {
        if (!input.value.trim()) return;

        button.disabled = true;
        button.textContent = "Scanning...";
    });
});
