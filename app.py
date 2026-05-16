# app.py

from flask import Flask, request, jsonify, render_template
from nlp_engine import get_best_answer

app = Flask(__name__)


# --- Route: Serve the Chat UI ---
@app.route("/")
def index():
    return render_template("index.html")


# --- Route: Handle Chat API Request ---
@app.route("/chat", methods=["POST"])
def chat():
    """
    Receives JSON: { "message": "user's question" }
    Returns JSON:  { "answer": "...", "matched_question": "...", "score": 0.xx }
    """
    data = request.get_json()

    if not data or "message" not in data:
        return jsonify({"error": "No message provided"}), 400

    user_message = data["message"].strip()

    if not user_message:
        return jsonify({"answer": "Please type a question!", "matched_question": None, "score": 0})

    result = get_best_answer(user_message)
    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True)