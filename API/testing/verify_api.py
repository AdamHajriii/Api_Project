import requests
import time
import subprocess
import sys
import json

def run_flask_app():
    """Start Flask app in a subprocess"""
    print("Starting Flask app...")
    process = subprocess.Popen([sys.executable, "app.py"], 
                               stdout=subprocess.PIPE, 
                               stderr=subprocess.PIPE)
    return process

def test_api():
    """Test API endpoints"""
    base_url = "http://localhost:5000"
    
    # Wait for server to start
    print("Waiting for server to start...")
    for i in range(10):
        try:
            requests.get(f"{base_url}/health")
            print("Server is up!")
            break
        except requests.ConnectionError:
            time.sleep(1)
    else:
        print("Failed to start server")
        return False

    # 1. Test Health Check
    try:
        resp = requests.get(f"{base_url}/health")
        assert resp.status_code == 200
        assert resp.json()['status'] == "healthy"
        print("✅ Health check passed")
    except Exception as e:
        print(f"❌ Health check failed: {e}")
        return False

    # 2. Test GET family name (Existing)
    try:
        resp = requests.get(f"{base_url}/api/family-name/Smith")
        assert resp.status_code == 200
        data = resp.json()
        assert data['family_name'] == "Smith"
        assert "England" in data['origin']
        print("✅ GET /api/family-name/Smith passed")
    except Exception as e:
        print(f"❌ GET existing name failed: {e}")
        return False

    # 3. Test POST family name (Existing)
    try:
        resp = requests.post(f"{base_url}/api/family-name", json={"family_name": "Wang"})
        assert resp.status_code == 200
        data = resp.json()
        assert data['family_name'] == "Wang"
        assert "China" in data['origin']
        print("✅ POST /api/family-name passed")
    except Exception as e:
        print(f"❌ POST existing name failed: {e}")
        return False

    # 4. Test GET Unknown name (Fallback)
    try:
        resp = requests.get(f"{base_url}/api/family-name/UnknownName123")
        assert resp.status_code == 200
        data = resp.json()
        assert data['origin'] == "Unknown"
        print("✅ GET unknown name fallback passed")
    except Exception as e:
        print(f"❌ GET unknown name failed: {e}")
        return False

    return True

if __name__ == "__main__":
    flask_process = run_flask_app()
    try:
        success = test_api()
        if success:
            print("\n🎉 All tests passed!")
            sys.exit(0)
        else:
            print("\n💥 Some tests failed.")
            sys.exit(1)
    finally:
        flask_process.terminate()
        flask_process.wait()
