import requests
import json

URL = "http://127.0.0.1:5000/auth/register"
DATA = {
    "username": "diag_user_" + str(hash("diag") % 1000),
    "password": "password123",
    "card_sequence": ["card1", "card2"]
}

print(f"Testing {URL} with data: {json.dumps(DATA)}")
try:
    response = requests.post(URL, json=DATA)
    print(f"Status: {response.status_code}")
    print(f"Response: {response.text}")
except Exception as e:
    print(f"Error: {e}")
