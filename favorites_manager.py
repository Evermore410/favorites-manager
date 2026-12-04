# Created by: Justin Sliech
# Created on: 12/3/2026
# Description: Provides functionality for adding, retrieving, and removing favorite items.

import json
import os

FAVORITES_FILE = "favorites.json"

def load_favorites():
    """Load saved favorites from the JSON file."""

    # Create an empty JSON file if one does not exist.
    if not os.path.exists(FAVORITES_FILE):
        with open(FAVORITES_FILE, "w") as file:
            json.dump({}, file)

    # Read and return the saved favorites.
    with open(FAVORITES_FILE, "r") as file:
        return json.load(file)


def add_favorite(user_id, item):
    """Add an item to user's favorites list."""

    # Validate the user ID and item.
    if not user_id:
        raise ValueError("User ID is required.")

    if not item:
        raise ValueError("Favorite item is required.")

    # Load exisiting favorites.
    all_favorites = load_favorites()

    # Create a favorites list if user does not have one.
    if str(user_id) not in all_favorites:
        all_favorites[str(user_id)] = []

    # Prevent duplicate favorite items.
    if item in all_favorites[str(user_id)]:
        raise ValueError("Item is already in favorites.")

    # ADd the item to the user's favorites.
    all_favorites[str(user_id)].append(item)

    # Save the updated favorites to the JSON file.
    with open(FAVORITES_FILE, "w") as file:
        json.dump(all_favorites, file, indent=4)

    return all_favorites[str(user_id)]


def get_favorites(user_id):
    """Retrieve all favorite items for a user."""

    # Validate the user ID.
    if not user_id:
        raise ValueError("User ID is required.")

    # Load exisiting favorites.
    all_favorites = load_favorites()

    # Check whether the user had any saved favorites.
    if str(user_id) not in all_favorites:
        raise ValueError("No favorites found for this user.")

    return all_favorites[str(user_id)]


def remove_favorite(user_id, item):
    """Remove an item from a user's favorites list."""

    # Validate the user ID and item.
    if not user_id:
        raise ValueError("User ID is required")
    if not item:
        raise ValueError("Favorite item is required.")

    # Load exisiting favorites.
    all_favorites = load_favorites()

    # Check whether the user has any saved favorites.
    if str(user_id) not in all_favorites:
        raise ValueError("No favorites found for this user.")

    # Check whether the item is in the user's favorites.
    if item not in all_favorites[str(user_id)]:
        raise ValueError("Item not found in favorites.")

    # Remove the item from the user's favorites.
    all_favorites[str(user_id)].remove(item)

    # Save the updated favorites to the JSON file.
    with open(FAVORITES_FILE, "w") as file:
        json.dump(all_favorites, file, indent=4)

    return all_favorites[str(user_id)]