import os
import json
from dotenv import load_dotenv
from flask import Flask, request

from security import is_valid_signature
from payments import mark_paid

load_dotenv()
app = Flask(__name__)

@app.route("/paystack-webhook", methods=["POST"])
def paystack_webhook():
    body = request.get_data()
    signature = request.headers.get("x-paystack-signature", "")
    secret = os.getenv("PAYSTACK_SECRET_KEY")

    if not is_valid_signature(secret, body, signature):
        return "invalid signature", 401

    event = json.loads(body)
    if event.get("event") != "charge.success":
        return "ignored", 200

    reference = event["data"]["reference"]
    amount = event["data"]["amount"]

    if mark_paid(reference, amount):
        print("Payment confirmed:", reference)
    else:
        print("Payment ignored (repeat, wrong amount or unknown):", reference)

    return "ok", 200

if __name__ == "__main__":
    app.run(port=5000)