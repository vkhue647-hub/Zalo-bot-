import os
import requests
from flask import Flask, request, jsonify

app = Flask(__name__)

BOT_TOKEN = os.environ["ZALO_BOT_TOKEN"]
SECRET = os.environ["ZALO_WEBHOOK_SECRET"]  # đúng chuỗi Secret Token bạn nhập trên Zalo
API = f"https://bot-api.zaloplatforms.com/bot{BOT_TOKEN}"


def send_message(chat_id, text):
    requests.post(f"{API}/sendMessage",
                  json={"chat_id": chat_id, "text": text},
                  timeout=10)


@app.get("/")
def health():
    return "ok"


@app.post("/webhook")
def webhook():
    if request.headers.get("X-Bot-Api-Secret-Token") != SECRET:
        return jsonify(message="Unauthorized"), 403

    body = request.get_json(silent=True) or {}
    data = body.get("result", body)  # phòng khi payload bọc trong "result"
    msg = data.get("message") or {}
    chat_id = (msg.get("chat") or {}).get("id")
    text = msg.get("text")

    if chat_id and text:
        send_message(chat_id, f"Bạn vừa nói: {text}")

    return jsonify(ok=True)


if __name__ == "__main__":
    app.run(port=3000)
