async function sendMessage() {
    const input = document.getElementById("user-input");
    const chatBox = document.getElementById("chat-box");

    const message = input.value.trim();
    if (!message) return;

    chatBox.innerHTML += "<p>You: " + message + "</p>";
    input.value = "";

    try {
        const response = await fetch("/chat", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({message: message})
        });

        const data = await response.json();
        chatBox.innerHTML += "<p>Learnora: " + data.reply + "</p>";
    } catch (error) {
        chatBox.innerHTML += "<p>Connection error!</p>";
    }
}
