from flask import Flask, request, jsonify
from prometheus_flask_exporter import PrometheusMetrics
app = Flask(__name__)
metrics = PrometheusMetrics(app)

@app.route("/")
def home():
    return jsonify({"message": "Price Calculator API is running"})


@app.route("/health")
def health():
    return jsonify({"status": "healthy"})


@app.route("/calculate")
def calculate():
    distance = request.args.get("distance", type=float)

    if distance is None or not 0 <= distance <= 10000:
        return jsonify({"error": "Invalid distance"}), 400

    base_price = 50
    price_per_km = 10

    total_price = base_price + (distance * price_per_km)

    return jsonify({
        "distance_km": distance,
        "total_price": round(total_price, 2),
        "currency": "INR"
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)