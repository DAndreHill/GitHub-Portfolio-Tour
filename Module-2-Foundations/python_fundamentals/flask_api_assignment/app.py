from flask import Flask, request, jsonify

app = Flask(__name__)

# GET endpoint that returns a greeting

@app.route("/hello", methods=["GET"])

def hello():

    name = request.args.get("name", "World")

    if not name.strip():

        name = "World"

    return jsonify({"message": f"Hello, {name}!"}), 200

# POST endpoint that calculates the sum

@app.route("/sum", methods=["POST"])

def calculate_sum():

    data = request.get_json(silent=True)

    # Check for missing or invalid input

    if not isinstance(data, dict) or "numbers" not in data:

        return jsonify({"error": "Missing numbers field"}), 400

    numbers = data["numbers"]

    if not isinstance(numbers, list):

        return jsonify({"error": "Numbers must be a list"}), 400

    if not all(type(n) in (int, float) for n in numbers):

        return jsonify({"error": "All values must be numbers"}), 400

    # Calculate and return the sum

    total = sum(numbers)

    return jsonify({"sum": total}), 200

# Start the Flask application on port 5000

if __name__ == "__main__":

    app.run(port=5000, debug=True)
    