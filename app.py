from django.db.models.expressions import result
from flask import Flask, render_template, request, jsonify
import google.generativeai as genai
import random

app = Flask(__name__)
genai.configure(api_key="AIzaSyDgZ8TTGPGvTjVDORwBdJVzZkXJwoCsxME")
model = genai.GenerativeModel("gemini-1.5-flash")
chat_history = [
    {"role" : "model", "parts": [ "Yooo 😘 I’m your playful, fun,  chatbot. Let’s chat!"]}

]
emojis =[ "😉", "😘", "😏", "🔥", "💋", "😍", "💃", "😜", "💖", "🥰", "😇", "🥂", "💖", "🤩", "😈"]

def spice_up_reply(reply:str) -> str:
    """
    Add emojis to the bot,s reply
    """
    reply += " " + random.choice (emojis)
    return reply

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    global chat_history
    user_message= request.json.get("message", "")

    if not user_message:
        return jsonify({"reply" : "Say something, cutie 😘"})

    chat_history.append({"role": "user", "past": [user_message]})

    chat = model.start_chat(history= chat_history)
    result = chat.send_message(user_message)
    bot_reply = result.text.strip()

    bot_reply= spice_up_reply(bot_reply)
    chat_history.append({"reply": "model", "parts" :[bot_reply]})


    return jsonify({"reply": bot_reply})

if __name__ == "__main__":
    app.run(debug=True, port=5000)



