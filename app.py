"""
Rule-Based AI Chatbot — Web Server (Flask)
===========================================
Serves the chatbot on localhost with a REST API.
The core logic (knowledge base, sanitization, fallback) is preserved
from the original console version.
"""

from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# ──────────────────────────────────────────────
# 1. KNOWLEDGE BASE  (Dictionary / Hash Map)
# ──────────────────────────────────────────────

knowledge_base: dict[str, str] = {
    "hello":           "Hello there! How can I help you today?",
    "hi":              "Hi! Nice to meet you. What can I do for you?",
    "hey":             "Hey! What's on your mind?",
    "how are you":     "I'm just a program, but thanks for asking! How can I assist you?",
    "your name":       "I'm RuleBot - a deterministic, rule-based chatbot.",
    "who are you":     "I'm RuleBot, a White Box AI chatbot built with Python. Everything I do is traceable and deterministic!",
    "help":            "You can ask me things like 'hello', 'how are you', 'your name', 'what can you do', 'who made you', or 'what is a chatbot'.",
    "what can you do":  "I can greet you, tell you my name, and demonstrate how a rule-based chatbot works using a dictionary lookup!",
    "thank you":       "You're welcome! Is there anything else I can help with?",
    "thanks":          "No problem at all! Feel free to ask me anything.",
    "bye":             "Goodbye! Have a great day!",
    "good morning":    "Good morning! Hope you're having a wonderful start to your day.",
    "good night":      "Good night! Sleep well and see you next time.",
    "who made you":    "I was built as a learning project to demonstrate rule-based AI architecture using Python and Flask.",
    "what is a chatbot": "A chatbot is a software application that simulates human conversation through text. I'm a rule-based one, meaning I follow explicit programmed rules!",
    "what is ai":      "AI (Artificial Intelligence) refers to systems designed to perform tasks that typically require human intelligence, like understanding language or making decisions.",
}

FALLBACK_RESPONSE: str = "I don't quite understand that. Try asking me something like 'hello', 'how are you', or type 'help' to see what I can do!"


# ──────────────────────────────────────────────
# 2. CORE LOGIC  (IPO Model)
# ──────────────────────────────────────────────

def sanitize_input(raw_input: str) -> str:
    """INPUT stage - normalise raw user text."""
    return raw_input.lower().strip()


def generate_response(sanitized_input: str) -> str:
    """PROCESS stage - O(1) dictionary lookup with fallback."""
    return knowledge_base.get(sanitized_input, FALLBACK_RESPONSE)


# ──────────────────────────────────────────────
# 3. ROUTES
# ──────────────────────────────────────────────

@app.route("/")
def index():
    """Serve the chat UI."""
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    """REST endpoint: accepts JSON { "message": "..." }, returns JSON response."""
    data = request.get_json(silent=True)
    if not data or "message" not in data:
        return jsonify({"reply": "Please send a valid message."}), 400

    raw = data["message"]
    clean = sanitize_input(raw)            # INPUT
    reply = generate_response(clean)       # PROCESS
    return jsonify({"reply": reply})       # OUTPUT


# ──────────────────────────────────────────────
# 4. ENTRY POINT
# ──────────────────────────────────────────────

if __name__ == "__main__":
    print("\n  RuleBot is live at  http://127.0.0.1:5000\n")
    app.run(debug=True, port=5000)
