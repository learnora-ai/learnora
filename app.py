
<!DOCTYPE html>
<html>
<head>
    <title>Learnora - AI Learning Companion</title>
    <link rel="stylesheet" href="{{ url_for('static', filename='style.css') }}">
</head>

<body>

    <!-- Welcome Animation -->
    <div id="welcome-screen">
        <div class="welcome-content">
            <h1>Welcome to Learnora</h1>
            <p>Your Smart AI Learning Companion</p>
            <span>Learn Smarter. Grow Better.</span>
        </div>
    </div>

    <!-- Main Chat Website -->
    <div id="main-website">

        <header>
            <h1>Learnora</h1>
            <p>Your Smart AI Learning Companion</p>
        </header>

        <main>
            <div class="chat-container">
                <h2>How can I help you today?</h2>
                <p>Ask anything. Learn something new.</p>

                <div id="chat-box">
                    <div class="bot-message">
                        Hello! I'm Learnora. How can I help you?
                    </div>
                </div>

                <div class="input-area">
                    <input type="text" id="user-input"
                    placeholder="Ask your question...">

                    <button onclick="sendMessage()">Send</button>
                </div>
            </div>
        </main>

    </div>

    <script src="{{ url_for('static', filename='script.js') }}"></script>

    <script>
        window.addEventListener("load", function() {
            setTimeout(function() {
                document.getElementById("welcome-screen")
                    .classList.add("hide-welcome");

                document.getElementById("main-website")
                    .classList.add("show-website");
            }, 3000);
        });
    </script>

</body>
</html>
