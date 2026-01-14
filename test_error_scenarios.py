import requests
import json
import subprocess
import time

def test_server_down():
    print("Testing Error Scenario: Server Not Running\n" + "="*50)
    
    # Try to stop the server first (gracefully)
    print("\nAttempting to test connection when server is down...")
    
    url = 'http://localhost:5000/echo'
    payload = {'message': 'Test', 'timestamp': '2026-01-14T10:40:00.000Z'}
    
    try:
        response = requests.post(url, json=payload, timeout=2)
        print(f"  Response Status: {response.status_code}")
        print(f"  [INFO] Server is still running - cannot test 'server down' scenario")
    except requests.exceptions.ConnectionError:
        print(f"  [PASSED] Connection error properly raised when server is down")
    except requests.exceptions.Timeout:
        print(f"  [PASSED] Timeout error properly raised")
    except Exception as e:
        print(f"  [ERROR] Unexpected error: {str(e)}")

def test_invalid_json():
    print("\n\nTesting Error Scenario: Invalid JSON\n" + "="*50)
    
    url = 'http://localhost:5000/echo'
    
    # Test malformed JSON
    try:
        response = requests.post(
            url,
            data='{"message": "incomplete',  # Invalid JSON
            headers={'Content-Type': 'application/json'}
        )
        data = response.json()
        print(f"  Status: {response.status_code}")
        print(f"  Response: {json.dumps(data, indent=2)}")
        if not data.get('success'):
            print(f"  [PASSED] Server properly handles invalid JSON")
        else:
            print(f"  [FAILED] Server should reject invalid JSON")
    except Exception as e:
        print(f"  [ERROR]: {str(e)}")

def test_cors_headers():
    print("\n\nTesting CORS Configuration\n" + "="*50)
    
    url = 'http://localhost:5000/echo'
    payload = {'message': 'CORS test', 'timestamp': '2026-01-14T10:40:00.000Z'}
    
    try:
        response = requests.post(url, json=payload)
        cors_header = response.headers.get('Access-Control-Allow-Origin')
        print(f"  Access-Control-Allow-Origin: {cors_header}")
        if cors_header:
            print(f"  [PASSED] CORS headers are present")
        else:
            print(f"  [WARNING] CORS headers not found")
    except Exception as e:
        print(f"  [ERROR]: {str(e)}")

if __name__ == '__main__':
    test_cors_headers()
    test_invalid_json()
    # test_server_down()  # Commented out as it requires stopping the server
