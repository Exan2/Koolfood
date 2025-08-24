#!/usr/bin/env python3
"""
Comprehensive Dialogflow Diagnostic Script
"""

import os
import sys
import json
from pathlib import Path

# Add the current directory to Python path
sys.path.append(str(Path(__file__).parent))

def check_credentials_file():
    """Check if credentials file exists and is valid"""
    print("🔍 STEP 1: Checking Credentials File")
    print("=" * 50)
    
    credentials_path = os.path.join(os.path.dirname(__file__), 'mira-chatbot-rsll-be1e9d228d0f.json')
    
    if not os.path.exists(credentials_path):
        print(f"   ❌ Credentials file not found: {credentials_path}")
        return False
    
    try:
        with open(credentials_path, 'r') as f:
            creds = json.load(f)
        
        print(f"   ✅ Credentials file found")
        print(f"   📧 Service account: {creds.get('client_email', 'N/A')}")
        print(f"   🆔 Project ID: {creds.get('project_id', 'N/A')}")
        print(f"   🔑 Private key ID: {creds.get('private_key_id', 'N/A')}")
        
        # Check if private key is present
        if 'private_key' in creds and creds['private_key']:
            print(f"   ✅ Private key is present")
        else:
            print(f"   ❌ Private key is missing or empty")
            return False
            
        return True
        
    except Exception as e:
        print(f"   ❌ Error reading credentials: {e}")
        return False

def test_google_auth_library():
    """Test if Google Auth library can load credentials"""
    print("\n🔍 STEP 2: Testing Google Auth Library")
    print("=" * 50)
    
    try:
        from google.oauth2 import service_account
        
        credentials_path = os.path.join(os.path.dirname(__file__), 'mira-chatbot-rsll-be1e9d228d0f.json')
        credentials = service_account.Credentials.from_service_account_file(credentials_path)
        
        print(f"   ✅ Google Auth library working")
        print(f"   📧 Service account email: {credentials.service_account_email}")
        print(f"   🆔 Project ID: {credentials.project_id}")
        print(f"   🔑 Token URI: {credentials.token_uri}")
        
        return True
        
    except Exception as e:
        print(f"   ❌ Google Auth library error: {e}")
        return False

def test_dialogflow_client():
    """Test if Dialogflow client can be created"""
    print("\n🔍 STEP 3: Testing Dialogflow Client")
    print("=" * 50)
    
    try:
        from google.cloud import dialogflow_v2 as dialogflow
        from google.oauth2 import service_account
        
        credentials_path = os.path.join(os.path.dirname(__file__), 'mira-chatbot-rsll-be1e9d228d0f.json')
        credentials = service_account.Credentials.from_service_account_file(credentials_path)
        
        # Try to create the client
        session_client = dialogflow.SessionsClient(credentials=credentials)
        
        print(f"   ✅ Dialogflow client created successfully")
        print(f"   🔗 Client type: {type(session_client)}")
        
        return True
        
    except Exception as e:
        print(f"   ❌ Dialogflow client error: {e}")
        return False

def test_dialogflow_api_call():
    """Test actual Dialogflow API call"""
    print("\n🔍 STEP 4: Testing Dialogflow API Call")
    print("=" * 50)
    
    try:
        from google.cloud import dialogflow_v2 as dialogflow
        from google.oauth2 import service_account
        
        credentials_path = os.path.join(os.path.dirname(__file__), 'mira-chatbot-rsll-be1e9d228d0f.json')
        credentials = service_account.Credentials.from_service_account_file(credentials_path)
        
        session_client = dialogflow.SessionsClient(credentials=credentials)
        project_id = "mira-chatbot-rsll"
        session_id = "test-session-123"
        
        # Create session path
        session = session_client.session_path(project_id, session_id)
        print(f"   ✅ Session path created: {session}")
        
        # Create text input
        text_input = dialogflow.TextInput(text="Hello", language_code="en")
        query_input = dialogflow.QueryInput(text=text_input)
        print(f"   ✅ Query input created")
        
        # Try the API call
        print(f"   🔄 Attempting API call...")
        response = session_client.detect_intent(session=session, query_input=query_input)
        
        print(f"   ✅ API call successful!")
        print(f"   📤 Response: {response.query_result.fulfillment_text}")
        print(f"   🎯 Intent: {response.query_result.intent.display_name}")
        
        return True
        
    except Exception as e:
        print(f"   ❌ API call failed: {e}")
        
        # Provide specific error analysis
        error_str = str(e)
        if "ACCESS_TOKEN_EXPIRED" in error_str:
            print(f"   🔍 Analysis: Token expired - need to regenerate service account key")
        elif "401" in error_str:
            print(f"   🔍 Analysis: Unauthorized - check service account permissions")
        elif "403" in error_str:
            print(f"   🔍 Analysis: Forbidden - API not enabled or insufficient permissions")
        elif "404" in error_str:
            print(f"   🔍 Analysis: Not found - project or agent doesn't exist")
        else:
            print(f"   🔍 Analysis: Unknown error - check network and configuration")
        
        return False

def provide_solutions():
    """Provide specific solutions based on the diagnosis"""
    print("\n🔧 SOLUTIONS BASED ON DIAGNOSIS:")
    print("=" * 50)
    
    print("1. 🔑 REGENERATE SERVICE ACCOUNT KEY:")
    print("   - Go to Google Cloud Console: https://console.cloud.google.com/")
    print("   - Navigate to IAM & Admin > Service Accounts")
    print("   - Find: dialogflow-integration@mira-chatbot-rsll.iam.gserviceaccount.com")
    print("   - Delete the old key (if exists)")
    print("   - Click 'Keys' tab > 'Add Key' > 'Create new key' (JSON)")
    print("   - Download and replace the current file")
    
    print("\n2. 👤 CHECK SERVICE ACCOUNT PERMISSIONS:")
    print("   - Go to IAM & Admin > IAM")
    print("   - Find your service account")
    print("   - Make sure it has these roles:")
    print("     * Dialogflow API Admin")
    print("     * Dialogflow Console Agent Editor")
    print("     * Service Account Token Creator")
    print("     * Service Account User")
    
    print("\n3. 🤖 VERIFY DIALOGFLOW AGENT:")
    print("   - Go to Dialogflow Console: https://dialogflow.cloud.google.com/")
    print("   - Select project: mira-chatbot-rsll")
    print("   - Check if an agent exists")
    print("   - If no agent, create one with basic greeting intent")
    
    print("\n4. 🔄 RESTART AND TEST:")
    print("   - Stop the current server")
    print("   - Run: python diagnose_dialogflow.py")
    print("   - Check if all steps pass")

def main():
    print("🚀 Dialogflow Comprehensive Diagnosis")
    print("=" * 50)
    
    all_passed = True
    
    # Step 1: Check credentials file
    if not check_credentials_file():
        all_passed = False
    
    # Step 2: Test Google Auth library
    if not test_google_auth_library():
        all_passed = False
    
    # Step 3: Test Dialogflow client
    if not test_dialogflow_client():
        all_passed = False
    
    # Step 4: Test actual API call
    if not test_dialogflow_api_call():
        all_passed = False
    
    # Summary
    print("\n" + "=" * 50)
    if all_passed:
        print("✅ ALL TESTS PASSED! Dialogflow is working correctly.")
    else:
        print("❌ SOME TESTS FAILED! Check the solutions below.")
        provide_solutions()
    
    return all_passed

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
