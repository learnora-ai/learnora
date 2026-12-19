
/* ChatGPT-style message alignment */

#chat-box {
    display: flex;
    flex-direction: column;
    gap: 18px;
    padding: 20px;
    overflow-y: auto;
}

/* User messages - RIGHT */
.user-message {
    align-self: flex-end;
    max-width: 75%;
    background: #f8d9eb;
    color: #333;
    padding: 12px 18px;
    border-radius: 18px 18px 4px 18px;
    text-align: left;
    overflow-wrap: anywhere;
}

/* Learnora responses - LEFT */
.bot-message {
    align-self: flex-start;
    max-width: 85%;
    background: #eee5fa;
    color: #333;
    padding: 14px 18px;
    border-radius: 18px 18px 18px 4px;
    text-align: left;
    line-height: 1.6;
    overflow-wrap: anywhere;
}
