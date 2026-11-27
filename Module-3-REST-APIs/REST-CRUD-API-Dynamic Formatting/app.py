
from flask import Flask, jsonify, request, send_from_directory

app = Flask(__name__)

books = [
    {"id": 1, "title": "The Great Gatsby", "author": "F. Scott Fitzgerald", "rating": 5},
    {"id": 2, "title": "1984", "author": "George Orwell", "rating": 2},
    {"id": 3, "title": "Atomic Habits", "author": "James Clear", "rating": 3},
    {"id": 4, "title": "The 7 Habits of Highly Effective People", "author": "Stephen R. Covey", "rating": 4}
]


@app.route("/")
def home():
    return send_from_directory(".", "index.html")


@app.route("/goodbooks", methods=["GET"])
def get_books():
    return jsonify(books), 200


@app.route("/goodbooks/<int:book_id>", methods=["GET"])
def get_book(book_id):
    book = next((b for b in books if b["id"] == book_id), None)
    if book is None:
        return jsonify({"error": "Book not found"}), 404
    return jsonify(book), 200


def validate_book(data):
    if not isinstance(data, dict):
        return "JSON object required"

    if not all(key in data for key in ("title", "author", "rating")):
        return "Title, author, and rating are required"

    if not isinstance(data["title"], str) or not data["title"].strip():
        return "A valid title is required"

    if not isinstance(data["author"], str) or not data["author"].strip():
        return "A valid author is required"

    rating = data["rating"]
    if type(rating) not in (int, float) or not 1 <= rating <= 5:
        return "Rating must be between 1 and 5"

    return None


@app.route("/goodbooks", methods=["POST"])
def add_book():
    data = request.get_json(silent=True)
    error = validate_book(data)

    if error:
        return jsonify({"error": error}), 400

    new_id = max((b["id"] for b in books), default=0) + 1

    new_book = {
        "id": new_id,
        "title": data["title"],
        "author": data["author"],
        "rating": data["rating"]
    }

    books.append(new_book)
    return jsonify(new_book), 201


@app.route("/goodbooks/<int:book_id>", methods=["PUT"])
def update_book(book_id):
    book = next((b for b in books if b["id"] == book_id), None)

    if book is None:
        return jsonify({"error": "Book not found"}), 404

    data = request.get_json(silent=True)
    error = validate_book(data)

    if error:
        return jsonify({"error": error}), 400

    book["title"] = data["title"]
    book["author"] = data["author"]
    book["rating"] = data["rating"]

    return jsonify(book), 200


@app.route("/goodbooks/<int:book_id>", methods=["DELETE"])
def delete_book(book_id):
    book = next((b for b in books if b["id"] == book_id), None)

    if book is None:
        return jsonify({"error": "Book not found"}), 404

    books.remove(book)
    return jsonify({"message": "Book deleted successfully"}), 200


if __name__ == "__main__":
    app.run(debug=True)