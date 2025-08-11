from flask import Flask, request, jsonify
import os
import requests

app = Flask(__name__)

SELAR_API_KEY = os.getenv("SELAR_API_KEY")
SELAR_API_BASE_URL = "https://api.selar.co/v2"

headers_template = {
    "Content-Type": "application/json"
}

@app.route("/")
def home():
    if not SELAR_API_KEY:
        return {"status": "error", "message": "SELAR_API_KEY not set in environment. Set SELAR_API_KEY in Render."}, 500
    return {"status": "ok", "message": "Selar API backend is running!"}

@app.route("/create-order", methods=["POST"])
def create_order():
    if not SELAR_API_KEY:
        return {"error": "SELAR_API_KEY not configured"}, 500
    data = request.json or {}
    required_fields = ["product_id", "amount", "currency", "customer"]
    for f in required_fields:
        if f not in data:
            return jsonify({"error": f"Missing field: {f}"}), 400
    customer_fields = ["email", "name", "phone"]
    for cf in customer_fields:
        if cf not in data.get("customer", {}):
            return jsonify({"error": f"Missing customer field: {cf}"}), 400
    headers = headers_template.copy()
    headers["Authorization"] = f"Bearer {SELAR_API_KEY}"
    try:
        resp = requests.post(f"{SELAR_API_BASE_URL}/orders", json=data, headers=headers, timeout=15)
        return jsonify(resp.json()), resp.status_code
    except requests.RequestException as e:
        return jsonify({"error": "request to Selar failed", "details": str(e)}), 502

@app.route("/get-orders", methods=["GET"])
def get_orders():
    if not SELAR_API_KEY:
        return {"error": "SELAR_API_KEY not configured"}, 500
    headers = headers_template.copy()
    headers["Authorization"] = f"Bearer {SELAR_API_KEY}"
    try:
        resp = requests.get(f"{SELAR_API_BASE_URL}/orders", headers=headers, timeout=15)
        return jsonify(resp.json()), resp.status_code
    except requests.RequestException as e:
        return jsonify({"error": "request to Selar failed", "details": str(e)}), 502

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
