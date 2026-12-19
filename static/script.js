
async function sendMessage() {
    const input = document.getElementById("user-input");
    const chatBox = document.getElementById("chat-box");

    const message = input.value.trim();

    if (!message) return;

    // User message on right side
    const userDiv = document.createElement("div");
    userDiv.className = "user-message";
    userDiv.textContent = message;
    chatBox.appendChild(userDiv);

    input.value = "";
    input.disabled = true;

    // AI loading message on left side
    const botDiv = document.createElement("div");
    botDiv.className = "bot-message";
    botDiv.textContent = "Learnora is thinking...";
    chatBox.appendChild(botDiv);

    chatBox.scrollTop = chatBox.scrollHeight;

    try {
        const response = await fetch("/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                message: message
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.reply || "Server error");
        }

        botDiv.textContent = data.reply || "No response received.";

    } catch (error) {
        botDiv.textContent =
            "Sorry! Something went wrong. Please try again.";

        console.error(error);

    } finally {
        input.disabled = false;
        input.focus();
        chatBox.scrollTop = chatBox.scrollHeight;
    }
}

// Send message using Enter key
document.addEventListener("DOMContentLoaded", function () {
    const input = document.getElementById("user-input");

    if (input) {
        input.addEventListener("keydown", function (event) {
            if (event.key === "Enter") {
                event.preventDefault();
                sendMessage();
            }
        });
    }
});
