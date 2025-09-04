from flask import Flask, request, jsonify

app = Flask(__name__)

# Simple chatbot logic
def chatbot_response(user_input):
    user_input = user_input.lower()

    if "hello" in user_input or "hi" in user_input:
        return "Hello! How can I help you today?"
    elif "your name" in user_input:
        return "I'm a Python Chatbot 🤖 built with Flask."
    elif "bye" in user_input:
        return "Goodbye! Have a nice day 👋"
    elif "help" in user_input:
        return "I can chat with you about basic topics. Try saying 'hello'."
    else:
        return "Sorry, I don't understand that yet."

# API route
@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message", "")
    bot_reply = chatbot_response(user_message)
    return jsonify({"reply": bot_reply})

if __name__ == "__main__":
    app.run(debug=True)
