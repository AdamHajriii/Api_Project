import requests
import time
import uuid
import sys

BASE_URL = "http://localhost:5000"

def test_points_system():
    # 1. Register a unique test user
    username = f"user_{uuid.uuid4().hex[:8]}"
    password = "password123"
    print(f"Registering user: {username}")
    requests.post(f"{BASE_URL}/auth/register", json={"username": username, "password": password})
    
    # 2. Login as user
    resp = requests.post(f"{BASE_URL}/auth/login", json={"username": username, "password": password})
    login_data = resp.json()
    user_token = login_data["access_token"]
    user_id = login_data["user_id"]
    
    # Check initial points
    resp = requests.get(f"{BASE_URL}/users/me", headers={"Authorization": f"Bearer {user_token}"})
    points = resp.json()["points"]
    print(f"Initial points: {points}")
    assert points == 0
    
    # 3. Submit a suggestion
    print("Submitting suggestion...")
    resp = requests.post(f"{BASE_URL}/suggestions", 
                         json={"suggested_name": "Antigravity", "origin": "Digital", "history": "AI Assistant"},
                         headers={"Authorization": f"Bearer {user_token}"})
    suggestion_id = resp.json()["id"]
    
    # 4. Login as admin
    resp = requests.post(f"{BASE_URL}/auth/login", json={"username": "admin", "password": "admin"})
    admin_token = resp.json()["access_token"]
    
    # 5. Approve suggestion
    print("Approving suggestion...")
    requests.put(f"{BASE_URL}/admin/suggestions/{suggestion_id}/approve", headers={"Authorization": f"Bearer {admin_token}"})
    
    # 6. Verify points +3
    resp = requests.get(f"{BASE_URL}/users/me", headers={"Authorization": f"Bearer {user_token}"})
    points = resp.json()["points"]
    print(f"Points after approval: {points}")
    assert points == 3
    
    # 7. Submit another suggestion
    print("Submitting second suggestion...")
    resp = requests.post(f"{BASE_URL}/suggestions", 
                         json={"suggested_name": "Deepmind", "origin": "Lab", "history": "Research"},
                         headers={"Authorization": f"Bearer {user_token}"})
    suggestion_id_2 = resp.json()["id"]
    
    # 8. Reject suggestion
    print("Rejecting suggestion...")
    requests.put(f"{BASE_URL}/admin/suggestions/{suggestion_id_2}/reject", 
                 json={"rejection_reason": "Duplicate"},
                 headers={"Authorization": f"Bearer {admin_token}"})
    
    # 9. Verify points -1 (3 -> 2)
    resp = requests.get(f"{BASE_URL}/users/me", headers={"Authorization": f"Bearer {user_token}"})
    points = resp.json()["points"]
    print(f"Points after rejection: {points}")
    assert points == 2
    
    # 10. Check Admin user list
    print("Checking admin users list...")
    resp = requests.get(f"{BASE_URL}/admin/users", headers={"Authorization": f"Bearer {admin_token}"})
    users = resp.json()
    test_user = next(u for u in users if u["id"] == user_id)
    print(f"Admin list points for {username}: {test_user['points']}")
    assert test_user["points"] == 2
    
    print("\nPoints system verification PASSED!")

if __name__ == "__main__":
    try:
        test_points_system()
    except Exception as e:
        print(f"\nVerification FAILED: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
