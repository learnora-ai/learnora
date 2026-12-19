
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: 'Segoe UI', Arial, sans-serif;
    background: linear-gradient(135deg, #ffe4ec, #fbcfe8, #f9a8d4);
    color: #70264b;
    min-height: 100vh;
    padding: 25px;
}

header {
    text-align: center;
    padding: 30px 10px;
}

header h1 {
    font-size: 42px;
    color: #be185d;
}

header p {
    color: #831843;
    margin-top: 8px;
}

main {
    max-width: 850px;
    margin: 20px auto;
}

.chat-container {
    background: rgba(255, 255, 255, 0.9);
    padding: 30px;
    border-radius: 22px;
    box-shadow: 0 10px 30px rgba(190, 24, 93, 0.15);
}

h2 {
    text-align: center;
    color: #be185d;
    margin-bottom: 12px;
}

.chat-container > p {
    text-align: center;
    margin-bottom: 22px;
}

#chat-box {
    background: #fff1f6;
    color: #3f2533;
    padding: 20px;
    border-radius: 15px;
    min-height: 180px;
    line-height: 1.8;
    margin-bottom: 18px;
    white-space: pre-wrap;
    overflow-wrap: anywhere;
}

.bot-message {
    background: #fce7f3;
    padding: 14px;
    border-radius: 12px;
    margin-bottom: 12px;
}

.input-area {
    display: flex;
    gap: 10px;
}

input {
    flex: 1;
    min-width: 0;
    padding: 15px;
    border: 2px solid #f9a8d4;
    border-radius: 12px;
    outline: none;
    font-size: 16px;
}

button {
    background: #db2777;
    color: white;
    border: none;
    padding: 14px 24px;
    border-radius: 12px;
    cursor: pointer;
    font-weight: bold;
}

button:hover {
    background: #be185d;
}

@media (max-width: 550px) {
    body {
        padding: 12px;
    }

    .chat-container {
        padding: 18px;
    }

    .input-area {
        flex-direction: column;
    }
}
