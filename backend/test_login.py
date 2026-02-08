import requests
import json

# Test login API
url = "http://localhost:8000/api/v1/auth/login/"
data = {
    "email": "admin@payroll.com",
    "password": "admin123"
}

try:
    response = requests.post(url, json=data)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    
    if response.status_code == 200:
        print("\n[SUCCESS] Login works!")
        token = response.json().get('access')
        print(f"Token received: {token[:50]}...")
    else:
        print(f"\n[ERROR] Login failed: {response.text}")
except Exception as e:
    print(f"[ERROR] {str(e)}")
