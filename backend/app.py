from flask import Flask, request, jsonify
from flask_cors import CORS
import uuid
import datetime

app = Flask(__name__)
CORS(app)

products = {}

# Create Product
@app.route('/product', methods=['POST'])
def create_product():
    data = request.json
    product_id = str(uuid.uuid4())

    products[product_id] = {
        "name": data["name"],
        "origin": data["origin"],
        "history": [],
        "created_at": str(datetime.datetime.now())
    }

    return jsonify({"product_id": product_id})

# Update Supply Chain Step
@app.route('/product/<id>/update', methods=['POST'])
def update_product(id):
    data = request.json

    if id not in products:
        return jsonify({"error": "Product not found"}), 404

    entry = {
        "location": data["location"],
        "timestamp": str(datetime.datetime.now()),
        "handler": data["handler"]
    }

    products[id]["history"].append(entry)

    return jsonify({"message": "Updated"})

# Get Product
@app.route('/product/<id>', methods=['GET'])
def get_product(id):
    return jsonify(products.get(id, {}))

# Anomaly Detection Trigger
@app.route('/detect/<id>', methods=['GET'])
def detect(id):
    from ai_engine import detect_anomaly

    product = products.get(id)
    if not product:
        return jsonify({"error": "Not found"})

    result = detect_anomaly(product["history"])
    return jsonify({"anomaly": result})

if __name__ == '__main__':
    app.run(debug=True)