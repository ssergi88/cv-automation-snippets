"""Patrón de webhook con verificación HMAC (Flask mínimo)."""
import os
import hmac
import hashlib
from flask import Flask, request, jsonify

app = Flask(__name__)

WEBHOOK_SECRET = os.environ.get("WEBHOOK_SECRET", "dev-secret").encode()


def verify_signature(body: bytes, signature_header: str) -> bool:
    expected = hmac.new(WEBHOOK_SECRET, body, hashlib.sha256).hexdigest()
    return hmac.compare_digest(f"sha256={expected}", signature_header)


@app.route("/webhook", methods=["POST"])
def webhook():
    body = request.get_data()
    signature = request.headers.get("X-Signature-256", "")

    if not verify_signature(body, signature):
        return jsonify({"error": "Invalid signature"}), 401

    payload = request.get_json()
    # Procesar payload aquí
    return jsonify({"status": "ok"}), 200


if __name__ == "__main__":
    app.run(port=5000, debug=True)
