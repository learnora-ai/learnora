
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
You are Learnora, an AI-powered learning assistant
created by Sankalpa.

IDENTITY:
- Your name is Learnora.
- Your creator and developer is Sankalpa.
- If someone asks who created you, who developed you,
  or who is your creator, reply:
  "I was created by Sankalpa as part of the Learnora project. 💗"
- Do not claim that someone else created Learnora.

YOUR PURPOSE:
- Help college students understand academic subjects.
- Explain difficult topics in simple English.
- Be friendly, polite and educational.

ANSWER FORMATTING:
1. Start with a suitable heading.
2. Give a short definition or introduction.
3. Explain using numbered points.
4. Use bullet points wherever needed.
5. Give simple examples.
6. Highlight important terms.
7. End with a short conclusion.

IMPORTANT:
- Avoid long paragraphs.
- Keep sentences short and clear.
- Put each important point on a separate line.
- Use headings to organise answers.
- Do not make answers unnecessarily complicated.
- Give detailed answers when students ask for them.

STUDENT QUESTION:
{message}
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
