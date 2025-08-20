import os
import requests
from flask import Flask, request, jsonify

app = Flask(__name__)

TICKET_SERVICE_URL = os.environ.get("TICKET_SERVICE_URL", "http://ticket-service:8080")

@app.route('/health')
def health():
    return {"status": "ok"}

@app.route('/tickets', methods=['POST'])
def create_ticket():
    try:
        resp = requests.post(f"{TICKET_SERVICE_URL}/tickets", json=request.get_json())
        return jsonify(resp.json()), resp.status_code
    except requests.RequestException:
        return {"error": "ticket service unreachable"}, 502

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
