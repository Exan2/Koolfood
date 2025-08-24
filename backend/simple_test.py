#!/usr/bin/env python3
"""
Simple Dialogflow Authentication Test
"""

import os
import sys
from pathlib import Path

# Add the current directory to Python path
sys.path.append(str(Path(__file__).parent))

def test_simple_auth():
    """Test simple authentication"""
    print("🧪 Simple Authentication Test")
    print("=" * 50)
    
    try:
        from google.oauth2 import service_account
        from google.cloud import dialogflow_v2 as dialogflow
        
        # Set credentials path
        credentials_path = os.path.join(os.path.dirname(__file__), 'mira-chatbot-rsll-be1e9d228d0f.json')
        
        if not os.path.exists(credentials_path):
            print(f"❌ Credentials file not found: {credentials_path}")
            return False
        
        print(f"✅ Credentials file found: {credentials_path}")
        
        # Load credentials
        credentials = service_account.Credentials.from_service_account_file(credentials_path)
        print(f"✅ Credentials loaded: {credentials.service_account_email}")
        
        # Create client
        client = dialogflow.SessionsClient(credentials=credentials)
        print(f"✅ SessionsClient created")
        
        # Test session path
        session = client.session_path("mira-chatbot-rsll", "test")
        print(f"✅ Session path created: {session}")
        
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def test_actual_call():
    """Test actual Dialogflow call"""
    print("\n🚀 Testing Actual Dialogflow Call")
    print("=" * 50)
    
    try:
        from dialogflow_integration import detect_intent_text
        
        response = detect_intent_text("mira-chatbot-rsll", "test", "hello")
        print(f"✅ Response: {response.fulfillment_text}")
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == "__main__":
    print("🚀 Simple Dialogflow Test")
    print("=" * 60)
    
    # Test 1: Simple authentication
    if test_simple_auth():
        print("\n✅ Basic authentication works!")
        
        # Test 2: Actual API call
        if test_actual_call():
            print("\n✅ Dialogflow API call works!")
        else:
            print("\n❌ Dialogflow API call failed")
    else:
        print("\n❌ Basic authentication failed")
