import requests

USERS_URL = "http://127.0.0.1:8000/users/"

def test_users_valid_credentials():
    """Valid admin credentials should return HTTP 200."""
    params = {"username": "admin", "password": "qwerty"}
    response = requests.get(USERS_URL, params=params)
    assert response.status_code == 200

def test_users_invalid_credentials():
    """Invalid admin credentials should return HTTP 401."""
    params = {"username": "admin", "password": "admin"}
    response = requests.get(USERS_URL, params=params)
    assert response.status_code == 401
