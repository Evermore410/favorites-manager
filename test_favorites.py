# Created by: Justin Sliech
# Created on: 12/3/2026
# Description: Tests the Favorites Management microservice API.

import requests


BASE_URL = "http://127.0.0.1:5003"


def test_add_favorite():
    """Test adding a favorite item."""

    print("\n--- ADD FAVORITE TEST ---")

    response = requests.post(
        f"{BASE_URL}/favorites/add",
        json={"user_id": 1, "item": "Chicken Quesadillas"}
    )

    print("Status:", response.status_code)
    print("Response:", response.json())

    assert response.status_code == 200


def test_get_favorites():
    """Test retrieving a user's favorites."""

    print("\n--- GET FAVORITES TEST ---")

    response = requests.post(
        f"{BASE_URL}/favorites/get",
        json={"user_id": 1}
    )

    print("Status:", response.status_code)
    print("Response:", response.json())

    assert response.status_code == 200
    assert "Chicken Quesadillas" in response.json()["favorites"]


def test_remove_favorite():
    """Test removing a favorite item."""

    print("\n--- REMOVE FAVORITE TEST ---")

    response = requests.post(
        f"{BASE_URL}/favorites/remove",
        json={"user_id": 1, "item": "Chicken Quesadillas"}
    )

    print("Status:", response.status_code)
    print("Response:", response.json())

    assert response.status_code == 200
    assert "Chicken Quesadillas" not in response.json()["favorites"]


def test_duplicate_favorite():
    """Test preventing duplicate favorite items."""

    print("\n--- DUPLICATE FAVORITE TEST ---")

    requests.post(
        f"{BASE_URL}/favorites/add",
        json={"user_id": 1, "item": "Spaghetti Bolognese"}
    )

    response = requests.post(
        f"{BASE_URL}/favorites/add",
        json={"user_id": 1, "item": "Spaghetti Bolognese"}
    )

    print("Status:", response.status_code)
    print("Response:", response.json())

    assert response.status_code == 400


def test_missing_user():
    """Test retrieving favorites for a user with no saved favorites."""

    print("\n--- MISSING USER TEST ---")

    response = requests.post(
        f"{BASE_URL}/favorites/get",
        json={"user_id": 999}
    )

    print("Status:", response.status_code)
    print("Response:", response.json())

    assert response.status_code == 404


def test_missing_fields():
    """Test a request with missing required fields."""

    print("\n--- MISSING FIELDS TEST ---")

    response = requests.post(
        f"{BASE_URL}/favorites/add",
        json={"user_id": 1}
    )

    print("Status:", response.status_code)
    print("Response:", response.json())

    assert response.status_code == 400


if __name__ == "__main__":
    try:
        test_add_favorite()
        test_get_favorites()
        test_remove_favorite()
        test_duplicate_favorite()
        test_missing_user()
        test_missing_fields()

        print("\nAll tests passed!")

    except AssertionError:
        print("\nA test failed.")

    except requests.exceptions.ConnectionError:
        print("\nCould not connect to the microservice. Make sure app.py is running.")