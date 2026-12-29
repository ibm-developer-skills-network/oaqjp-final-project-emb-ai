const form = document.getElementById("emotion_form");
const button = form.querySelector("button");
const message = document.getElementById("message");
const result = document.getElementById("result");

function capitalize(word) {
    return word[0].toUpperCase() + word.slice(1);
}

function showResult(data) {
    document.getElementById("dominant").textContent = "Dominant emotion: " + data.dominant;
    const rows = Object.entries(data.scores)
        .sort((a, b) => b[1] - a[1])
        .map(([emotion, score]) => {
            const percent = Math.round(score * 100) + "%";
            const row = document.createElement("li");
            row.classList.toggle("top", emotion === data.dominant);
            const name = document.createElement("span");
            name.textContent = capitalize(emotion);
            const track = document.createElement("span");
            track.className = "track";
            const bar = document.createElement("span");
            bar.className = "bar";
            bar.style.width = percent;
            track.append(bar);
            const value = document.createElement("span");
            value.className = "value";
            value.textContent = percent;
            row.append(name, track, value);
            return row;
        });
    document.getElementById("scores").replaceChildren(...rows);
    result.hidden = false;
}

form.addEventListener("submit", async (event) => {
    event.preventDefault();
    button.disabled = true;
    result.hidden = true;
    message.textContent = "Analyzing…";
    try {
        const response = await fetch("api/emotions", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ text: document.getElementById("textToAnalyze").value })
        });
        const data = await response.json();
        if (response.ok) {
            showResult(data);
            message.textContent = "Analysis complete.";
        } else {
            message.textContent = data.error;
        }
    } catch {
        message.textContent = "Could not reach the server. Please try again.";
    } finally {
        button.disabled = false;
    }
});
