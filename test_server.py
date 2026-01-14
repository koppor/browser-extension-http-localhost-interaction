import requests
import json

def test_echo_endpoint():
    url = 'http://localhost:5000/echo'
    
    test_cases = [
        {
            'name': 'Valid message test',
            'payload': {'message': 'Hello from test', 'timestamp': '2026-01-14T10:40:00.000Z'},
            'expected_success': True
        },
        {
            'name': 'Empty message test',
            'payload': {'message': '', 'timestamp': '2026-01-14T10:40:00.000Z'},
            'expected_success': True
        },
        {
            'name': 'Long message test',
            'payload': {'message': 'A' * 1000, 'timestamp': '2026-01-14T10:40:00.000Z'},
            'expected_success': True
        }
    ]
    
    print("Testing Echo Server Endpoint\n" + "="*50)
    
    for test in test_cases:
        print(f"\n{test['name']}:")
        try:
            response = requests.post(url, json=test['payload'])
            data = response.json()
            print(f"  Status: {response.status_code}")
            print(f"  Response: {json.dumps(data, indent=2)}")
            
            if data.get('success') == test['expected_success']:
                print(f"  [PASSED]")
            else:
                print(f"  [FAILED]")
        except Exception as e:
            print(f"  [ERROR]: {str(e)}")

if __name__ == '__main__':
    test_echo_endpoint()
