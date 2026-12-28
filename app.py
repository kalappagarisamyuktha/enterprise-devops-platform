from flask import Flask, jsonify

app = Flask(__name__)

inventory = [
    {"id": 1, "name": "Engine Filter", "quantity": 50},
    {"id": 2, "name": "Fuel Pump", "quantity": 25},
    {"id": 3, "name": "Oil Filter", "quantity": 100}
]

@app.route("/")
def home():
    return jsonify({
        "message": "Enterprise Inventory Platform",
        "status": "Running"
    })

@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200

@app.route("/inventory")
def get_inventory():
    return jsonify(inventory)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
