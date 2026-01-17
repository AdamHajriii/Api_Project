import requests
import json

url = "http://localhost:5001/auth/register"
payload = {
    "username": "testuser_repro",
    "password": "password123",
    "card_sequence": ["card_1", "card_2", "card_3"]
}

headers = {
    "Content-Type": "application/json"
}

try:
    response = requests.post(url, json=payload, headers=headers)
    print(f"Status Code: {response.status_code}")
    print("Response Body:")
    print(json.dumps(response.json(), indent=2))
except Exception as e:
    print(f"Error: {e}")
