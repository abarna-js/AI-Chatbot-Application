from flask import Flask, jsonify, render_template, request, session
from dotenv import load_dotenv
from chatbot import create_chatbot
import os
import secrets

load_dotenv()
app = Flask(
    __name__,
    template_folder="../frontend",
    static_folder="../frontend",
    static_url_path="/static",
)
app.secret_key = os.getenv("FLASK_SECRET_KEY") or secrets.token_hex(32)
app.config.update(SESSION_COOKIE_HTTPONLY=True, SESSION_COOKIE_SAMESITE="Lax")

@app.get("/")
def home():
    return render_template("index.html")

@app.post("/chat")
def chat():
    payload = request.get_json(silent=True) or {}
    message = (payload.get("message") or "").strip()
    style = payload.get("personality", "helpful")
    if not message:
        return jsonify({"error": "Please enter a message."}), 400
    if len(message) > 4000:
        return jsonify({"error": "Message is too long. Please keep it under 4000 characters."}), 400

    history = session.get("conversation_history", [])
    try:
        bot = create_chatbot()
        reply = bot.get_response(message, history, style)
        history.extend([
            {"role": "user", "content": message},
            {"role": "assistant", "content": reply},
        ])
        session["conversation_history"] = history[-20:]
        return jsonify({"reply": reply})
    except Exception as exc:
        app.logger.exception("Chatbot request failed")
        # Avoid returning secrets or internal tracebacks to the browser.
        return jsonify({"error": "The AI service could not respond. Check your API key, internet connection, and API quota, then try again."}), 502

@app.post("/reset")
def reset():
    session.pop("conversation_history", None)
    return jsonify({"message": "Conversation history cleared."})

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=int(os.getenv("PORT", "5000")), debug=False)
