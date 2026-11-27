from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/purchase', methods=['POST'])
def purchase():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON data"}), 400

    required = [
        "product_id", "description", "customer_name",
        "email", "price", "online"
    ]

    if any(field not in data for field in required):
        return jsonify({"error": "Missing purchase information"}), 400

    return jsonify({
        "message": "Purchase received successfully!",
        "purchase": data
    }), 200

if __name__ == "__main__":

    app.run(debug=True, port=5001)
