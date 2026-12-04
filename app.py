# Created by: Justin Sliech
# Created on: 12/3/2026
# Description: Provides a Flask REST API for managing user favorites.


from flask import Flask, request, jsonify
from favorites_manager import add_favorite, get_favorites, remove_favorite

app = Flask(__name__)


@app.route("/favorites/add", methods=["POST"])
def add_user_favorite():
    """Add an item to a user's favorites list."""

    data = request.get_json()

    # Check that the request contains JSON data.
    if not data:
        return jsonify({"error": "Request must contain JSON data"}), 400

    # Check that the required fields are present.
    if "user_id" not in data or "item" not in data:
        return jsonify({"error": "Missing required fields"}), 400

    try:
        result = add_favorite(data["user_id"], data["item"])

        return jsonify({
            "message": "Favorite added successfully",
            "favorites": result
        }), 200

    except ValueError as error:
        return jsonify({"error": str(error)}), 400


@app.route("/favorites/get", methods=["POST"])
def retrieve_user_favorites():
    """Retrieve all favorite items for a user."""

    data = request.get_json()

    # Check that the request contains JSON data.
    if not data:
        return jsonify({"error": "Request must contain JSON data"}), 400

    # Check that the user ID is present.
    if "user_id" not in data:
        return jsonify({"error": "Missing required field: user_id"}), 400

    try:
        result = get_favorites(data["user_id"])

        return jsonify({
            "user_id": data["user_id"],
            "favorites": result
        }), 200

    except ValueError as error:
        return jsonify({"error": str(error)}), 404


@app.route("/favorites/remove", methods=["POST"])
def remove_user_favorite():
    """Remove an item from a user's favorites list."""

    data = request.get_json()

    # Check that the request contains JSON data.
    if not data:
        return jsonify({"error": "Request must contain JSON data"}), 400

    # Check that the required fields are present.
    if "user_id" not in data or "item" not in data:
        return jsonify({"error": "Missing required fields"}), 400

    try:
        result = remove_favorite(data["user_id"], data["item"])

        return jsonify({
            "message": "Favorite removed successfully",
            "favorites": result
        }), 200

    except ValueError as error:
        return jsonify({"error": str(error)}), 404


if __name__ == "__main__":
    app.run(port=5003, debug=True)
