import requests
import json
import random
import string

BASE_URL = "http://localhost:5001"

def get_random_string(length):
    return ''.join(random.choice(string.ascii_lowercase) for _ in range(length))

def test_flow():
    username = f"test_{get_random_string(5)}"
    password = "password123"
    card_sequence = ["card_1", "card_5", "card_9"]

    print(f"Testing with username: {username}")

    # 1. Register
    reg_data = {
        "username": username,
        "password": password,
        "card_sequence": card_sequence
    }
    print("Attempting registration...")
    try:
        r = requests.post(f"{BASE_URL}/auth/register", json=reg_data)
        print(f"Registration Status: {r.status_code}")
        if r.status_code != 201:
            print(f"Registration failed: {r.text}")
            return
    except Exception as e:
        print(f"Registration request failed: {e}")
        return

    # 2. Login
    login_data = {
        "username": username,
        "password": password
    }
    print("Attempting login...")
    try:
        r = requests.post(f"{BASE_URL}/auth/login", json=login_data)
        print(f"Login Status: {r.status_code}")
        if r.status_code == 200:
            print("Login successful!")
            print(f"Response: {r.json()}")
        else:
            print(f"Login failed: {r.text}")
    except Exception as e:
        print(f"Login request failed: {e}")

if __name__ == "__main__":
    test_flow()
