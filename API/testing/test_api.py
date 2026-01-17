"""
API Endpoint Testing Script
Tests all endpoints to verify they're working correctly
"""
import requests
import json

BASE_URL = "http://localhost:5000"

def test_endpoint(method, path, data=None, token=None, description=""):
    """Test a single endpoint"""
    url = f"{BASE_URL}{path}"
    headers = {"Content-Type": "application/json"}
    
    if token:
        headers["Authorization"] = f"Bearer {token}"
    
    print(f"\n{'='*60}")
    print(f"Testing: {description}")
    print(f"Method: {method} | Path: {path}")
    print(f"{'='*60}")
    
    try:
        if method == "GET":
            response = requests.get(url, headers=headers)
        elif method == "POST":
            response = requests.post(url, json=data, headers=headers)
        elif method == "PUT":
            response = requests.put(url, json=data, headers=headers)
        elif method == "DELETE":
            response = requests.delete(url, headers=headers)
        
        print(f"Status: {response.status_code}")
        
        if response.status_code < 400:
            print(f"✓ SUCCESS")
            try:
                print(f"Response: {json.dumps(response.json(), indent=2)}")
            except:
                print(f"Response: {response.text}")
        else:
            print(f"✗ FAILED")
            print(f"Response: {response.text}")
        
        return response
    except Exception as e:
        print(f"✗ ERROR: {str(e)}")
        return None


def main():
    print("\n" + "="*60)
    print("FAMILY NAME API - ENDPOINT TEST")
    print("="*60)
    
    # Test 1: Health Check
    test_endpoint("GET", "/health", description="Health Check")
    
    # Test 2: Home Page
    test_endpoint("GET", "/", description="Home Page / API Info")
    
    # Test 3: Register User
    register_data = {
        "username": "testuser",
        "password": "password123"
    }
    test_endpoint("POST", "/api/register", data=register_data, 
                  description="Register Test User")
    
    # Test 4: Login as Admin
    login_data = {
        "username": "admin",
        "password": "admin"
    }
    response = test_endpoint("POST", "/api/login", data=login_data,
                            description="Login as Admin")
    
    admin_token = None
    if response and response.status_code == 200:
        admin_token = response.json().get("access_token")
        print(f"Admin Token: {admin_token[:50]}...")
    
    # Test 5: Login as User
    user_login_data = {
        "username": "testuser",
        "password": "password123"
    }
    response = test_endpoint("POST", "/api/login", data=user_login_data,
                            description="Login as User")
    
    user_token = None
    if response and response.status_code == 200:
        user_token = response.json().get("access_token")
        print(f"User Token: {user_token[:50]}...")
    
    # Test 6: Get Current User (with token)
    if user_token:
        test_endpoint("GET", "/api/user", token=user_token,
                     description="Get Current User Profile")
    
    # Test 7: List Family Names
    test_endpoint("GET", "/api/family-names", 
                  description="List All Family Names")
    
    # Test 8: Get Family Name by ID
    test_endpoint("GET", "/api/family-names/1",
                  description="Get Family Name by ID (Trabelsi)")
    
    # Test 9: Search Family Name by Name
    test_endpoint("GET", "/api/family-names/search/Trabelsi",
                  description="Search Family Name (Trabelsi)")
    
    # Test 10: Post Comment (with user token)
    if user_token:
        comment_data = {
            "family_name_id": 1,
            "family_name": "Trabelsi",
            "comment_text": "Test comment from automated script!"
        }
        test_endpoint("POST", "/api/comments", data=comment_data, token=user_token,
                     description="Post Comment as User")
    
    # Test 11: Get All Comments
    test_endpoint("GET", "/api/comments",
                  description="Get All Comments")
    
    # Test 12: Get Comments for Family Name
    test_endpoint("GET", "/api/family-names/1/comments",
                  description="Get Comments for Trabelsi")
    
    print("\n" + "="*60)
    print("TESTING COMPLETE")
    print("="*60)
    print("\nIf you see '404 NOT FOUND' errors, check:")
    print("1. Server is running (python app.py)")
    print("2. URL includes /api prefix")
    print("3. No typos in endpoint names")
    print("="*60 + "\n")


if __name__ == "__main__":
    main()
