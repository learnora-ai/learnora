
from flask import Flask, render_template, request, jsonify
from google import genai
import os

app = Flask(__name__)

client = genai.Client(
    api_key=os.environ.get("GEMINI_API_KEY")
)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json()
        message = data.get("message", "").strip()

        if not message:
            return jsonify({"reply": "Please enter a question."})

        prompt = f"""
        You are Learnora, an AI learning assistant for college students.

        Answer the following question in simple, clear language.

        Follow this format whenever suitable:

        1. Start with a short heading.
        2. Give a brief definition or introduction.
        3. Explain the answer using numbered points.
        4. Use bullet points for lists.
        5. Include a simple example when useful.
        6. End with a short conclusion.

        IMPORTANT:
        - Avoid long paragraphs.
        - Keep sentences short.
        - Put each important point on a separate line.
        - Use headings to organise the answer.
        - Make answers easy for students to understand.

        Student's question: {message}
        """

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        return jsonify({
            "reply": response.text or "No answer received."
        })

    except Exception as e:
        print("GEMINI ERROR:", repr(e))
        return jsonify({
            "reply": "AI is busy. Please try again."
        }), 500

if __name__ == "__main__":
    app.run(debug=True)
