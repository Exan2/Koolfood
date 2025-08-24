#!/usr/bin/env python3
"""
Comprehensive Dialogflow Authentication Test
"""

import os
import json
import sys
from pathlib import Path

# Add the current directory to Python path
sys.path.append(str(Path(__file__).parent))

def test_credentials_file():
    """Test if the credentials file is valid and readable"""
    print("🔍 Testing Credentials File...")
    print("=" * 50)
    
    credentials_path = os.path.join(os.path.dirname(__file__), 'mira-chatbot-rsll-be1e9d228d0f.json')
    
    if not os.path.exists(credentials_path):
        print(f"   ❌ Credentials file not found: {credentials_path}")
        return False
    
    try:
        with open(credentials_path, 'r') as f:
            creds = json.load(f)
        
        # Validate required fields
        required_fields = ['type', 'project_id', 'private_key_id', 'private_key', 'client_email']
        missing_fields = [field for field in required_fields if field not in creds]
        
        if missing_fields:
            print(f"   ❌ Missing required fields: {missing_fields}")
            return False
        
        print(f"   ✅ Credentials file found and valid")
        print(f"   📧 Service account: {creds.get('client_email', 'N/A')}")
        print(f"   🆔 Project ID: {creds.get('project_id', 'N/A')}")
        print(f"   🔑 Private key ID: {creds.get('private_key_id', 'N/A')}")
        print(f"   📏 Private key length: {len(creds.get('private_key', ''))} characters")
        
        return True
        
    except json.JSONDecodeError as e:
        print(f"   ❌ Invalid JSON in credentials file: {e}")
        return False
    except Exception as e:
        print(f"   ❌ Error reading credentials: {e}")
        return False

def test_google_auth_libraries():
    """Test if required Google Auth libraries are available"""
    print("\n📚 Testing Google Auth Libraries...")
    print("=" * 50)
    
    try:
        from google.oauth2 import service_account
        print("   ✅ google.oauth2.service_account imported successfully")
    except ImportError as e:
        print(f"   ❌ google.oauth2.service_account import failed: {e}")
        print("   💡 Install with: pip install google-auth")
        return False
    
    try:
        from google.cloud import dialogflow_v2 as dialogflow
        print("   ✅ google.cloud.dialogflow_v2 imported successfully")
    except ImportError as e:
        print(f"   ❌ google.cloud.dialogflow_v2 import failed: {e}")
        print("   💡 Install with: pip install google-cloud-dialogflow")
        return False
    
    return True

def test_credentials_loading():
    """Test if credentials can be loaded and are valid"""
    print("\n🔑 Testing Credentials Loading...")
    print("=" * 50)
    
    try:
        from google.oauth2 import service_account
        
        credentials_path = os.path.join(os.path.dirname(__file__), 'mira-chatbot-rsll-be1e9d228d0f.json')
        
        # Test with explicit scopes
        scopes = [
            'https://www.googleapis.com/auth/cloud-platform',
            'https://www.googleapis.com/auth/dialogflow'
        ]
        
        credentials = service_account.Credentials.from_service_account_file(
            credentials_path,
            scopes=scopes
        )
        
        print(f"   ✅ Credentials loaded successfully")
        print(f"   📧 Service account: {credentials.service_account_email}")
        print(f"   🆔 Project ID: {credentials.project_id}")
        print(f"   🔑 Scopes: {credentials.scopes}")
        print(f"   ⏰ Expired: {credentials.expired}")
        
        # Test token refresh
        if credentials.expired:
            print(f"   ⚠️ Credentials expired, testing refresh...")
            try:
                credentials.refresh(None)
                print(f"   ✅ Credentials refreshed successfully")
            except Exception as e:
                print(f"   ❌ Credentials refresh failed: {e}")
                return False
        
        return True
        
    except Exception as e:
        print(f"   ❌ Credentials loading failed: {e}")
        return False

def test_dialogflow_client():
    """Test if Dialogflow client can be created"""
    print("\n🤖 Testing Dialogflow Client...")
    print("=" * 50)
    
    try:
        from google.cloud import dialogflow_v2 as dialogflow
        from google.oauth2 import service_account
        
        credentials_path = os.path.join(os.path.dirname(__file__), 'mira-chatbot-rsll-be1e9d228d0f.json')
        
        scopes = [
            'https://www.googleapis.com/auth/cloud-platform',
            'https://www.googleapis.com/auth/dialogflow'
        ]
        
        credentials = service_account.Credentials.from_service_account_file(
            credentials_path,
            scopes=scopes
        )
        
        # Create client
        session_client = dialogflow.SessionsClient(credentials=credentials)
        print(f"   ✅ Dialogflow SessionsClient created successfully")
        
        # Test session path creation
        project_id = "mira-chatbot-rsll"
        session_id = "test-session"
        session = session_client.session_path(project_id, session_id)
        print(f"   ✅ Session path created: {session}")
        
        return True
        
    except Exception as e:
        print(f"   ❌ Dialogflow client creation failed: {e}")
        return False

def test_actual_dialogflow_call():
    """Test actual Dialogflow API call"""
    print("\n🚀 Testing Actual Dialogflow API Call...")
    print("=" * 50)
    
    try:
        from dialogflow_integration import detect_intent_text
        
        project_id = "mira-chatbot-rsll"
        session_id = "test-session-123"
        test_message = "Hello"
        
        print(f"   📋 Test Parameters:")
        print(f"      Project ID: {project_id}")
        print(f"      Session ID: {session_id}")
        print(f"      Test Message: {test_message}")
        print()
        
        response = detect_intent_text(project_id, session_id, test_message)
        
        print(f"   ✅ Dialogflow API call successful!")
        print(f"   📤 Response: {response.fulfillment_text}")
        print(f"   🎯 Intent: {response.intent.display_name}")
        
        return True
        
    except Exception as e:
        print(f"   ❌ Dialogflow API call failed: {e}")
        return False

def provide_solutions():
    """Provide solutions based on the test results"""
    print("\n🔧 SOLUTIONS TO TRY:")
    print("=" * 50)
    
    print("1. 🔑 REGENERATE SERVICE ACCOUNT KEY:")
    print("   - Go to Google Cloud Console: https://console.cloud.google.com/")
    print("   - Navigate to IAM & Admin > Service Accounts")
    print("   - Find: dialogflow-bot@mira-chatbot-rsll.iam.gserviceaccount.com")
    print("   - Click 'Keys' tab > 'Add Key' > 'Create new key' (JSON)")
    print("   - Download and replace the current file")
    
    print("\n2. 🚀 ENABLE DIALOGFLOW API:")
    print("   - Go to APIs & Services > Library")
    print("   - Search for 'Dialogflow API'")
    print("   - Click 'Enable'")
    
    print("\n3. 👤 CHECK SERVICE ACCOUNT PERMISSIONS:")
    print("   - Go to IAM & Admin > IAM")
    print("   - Find your service account")
    print("   - Add these roles:")
    print("     * Dialogflow API Admin")
    print("     * Dialogflow Console Agent Editor")
    print("     * Service Account Token Creator")
    print("     * Service Account User")
    
    print("\n4. 🤖 CREATE DIALOGFLOW AGENT:")
    print("   - Go to Dialogflow Console: https://dialogflow.cloud.google.com/")
    print("   - Select project: mira-chatbot-rsll")
    print("   - Create a new agent if none exists")
    print("   - Add a simple greeting intent")
    
    print("\n5. 🔄 RESTART THE APPLICATION:")
    print("   - Stop the current server")
    print("   - Run: python main.py")
    print("   - Test again")

def main():
    print("🚀 Comprehensive Dialogflow Authentication Test")
    print("=" * 60)
    
    tests = [
        ("Credentials File", test_credentials_file),
        ("Google Auth Libraries", test_google_auth_libraries),
        ("Credentials Loading", test_credentials_loading),
        ("Dialogflow Client", test_dialogflow_client),
        ("Actual API Call", test_actual_dialogflow_call)
    ]
    
    results = []
    
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"   ❌ {test_name} test crashed: {e}")
            results.append((test_name, False))
    
    # Summary
    print("\n📊 TEST SUMMARY:")
    print("=" * 60)
    
    passed = 0
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"   {status} {test_name}")
        if result:
            passed += 1
    
    print(f"\n   Overall: {passed}/{len(results)} tests passed")
    
    if passed < len(results):
        print("\n❌ Some tests failed. Check the solutions below:")
        provide_solutions()
        return False
    else:
        print("\n✅ All tests passed! Dialogflow should work correctly.")
        return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
