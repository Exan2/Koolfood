import requests
import json

def test_dialogflow_endpoint():
    # First, let's test the login to get a token
    login_data = {
        "username": "testuser",
        "password": "password123"
    }
    
    try:
        # Login to get token
        login_response = requests.post('http://localhost:8000/token', json=login_data)
        print(f"Login status: {login_response.status_code}")
        
        if login_response.status_code == 200:
            token_data = login_response.json()
            token = token_data['access_token']
            print(f"Got token: {token[:20]}...")
            
            # Test dialogflow endpoint
            dialogflow_data = {
                "message": "Hello, can you help me order a pizza?"
            }
            
            headers = {
                'Authorization': f'Bearer {token}',
                'Content-Type': 'application/json'
            }
            
            dialogflow_response = requests.post('http://localhost:8000/dialogflow', 
                                             json=dialogflow_data, 
                                             headers=headers)
            
            print(f"Dialogflow status: {dialogflow_response.status_code}")
            if dialogflow_response.status_code == 200:
                result = dialogflow_response.json()
                print(f"Dialogflow response: {result}")
            else:
                print(f"Dialogflow error: {dialogflow_response.text}")
        else:
            print(f"Login failed: {login_response.text}")
            
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    test_dialogflow_endpoint()
