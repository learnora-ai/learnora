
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
            return jsonify({
                "reply": "Please enter a question."
            })

        prompt = f"""
You are Learnora, an AI learning companion.

Your creator and developer is Sankalpa.
Google Gemini is the AI technology powering your responses.

If someone asks who created you, say:
"I am Learnora, created by Sankalpa!
I use Google Gemini to power my AI responses."

Answer academic questions in simple,
clear and student-friendly language.

User question: {message}
"""

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        return jsonify({
            "reply": response.text
        })

    except Exception as e:
        print("Gemini Error:", repr(e))

        return jsonify({
            "reply": "Sorry! Something went wrong. Please try again."
        }), 500


if __name__ == "__main__":
    app.run()
