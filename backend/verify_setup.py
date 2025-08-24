#!/usr/bin/env python3
"""
Verify Dialogflow Setup and Identify Issues
"""

import os
import json
import sys
from pathlib import Path

# Add the current directory to Python path
sys.path.append(str(Path(__file__).parent))

def check_credentials_file():
    """Check if credentials file exists and is valid"""
    print("🔍 Checking Credentials File...")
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
        
        return True
        
    except json.JSONDecodeError as e:
        print(f"   ❌ Invalid JSON in credentials file: {e}")
        return False
    except Exception as e:
        print(f"   ❌ Error reading credentials: {e}")
        return False

def check_environment_variable():
    """Check if environment variable is set"""
    print("\n🌍 Checking Environment Variable...")
    print("=" * 50)
    
    creds_path = os.getenv('GOOGLE_APPLICATION_CREDENTIALS')
    if creds_path:
        print(f"   ✅ GOOGLE_APPLICATION_CREDENTIALS is set: {creds_path}")
        if os.path.exists(creds_path):
            print(f"   ✅ Path exists and is accessible")
            return True
        else:
            print(f"   ❌ Path does not exist: {creds_path}")
            return False
    else:
        print(f"   ❌ GOOGLE_APPLICATION_CREDENTIALS is not set")
        print(f"   💡 Set it with: $env:GOOGLE_APPLICATION_CREDENTIALS = 'C:\\nlpchatbot\\backend\\mira-chatbot-rsll-be1e9d228d0f.json'")
        return False

def check_google_auth_libraries():
    """Check if required libraries are installed"""
    print("\n📚 Checking Google Auth Libraries...")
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

def check_credentials_loading():
    """Check if credentials can be loaded with scopes"""
    print("\n🔑 Checking Credentials Loading...")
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
        
        return True
        
    except Exception as e:
        print(f"   ❌ Credentials loading failed: {e}")
        return False

def check_dialogflow_client():
    """Check if Dialogflow client can be created"""
    print("\n🤖 Checking Dialogflow Client...")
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

def provide_next_steps():
    """Provide next steps based on the verification results"""
    print("\n🎯 NEXT STEPS:")
    print("=" * 50)
    
    print("1. 🔑 REGENERATE SERVICE ACCOUNT KEY (MOST IMPORTANT):")
    print("   - Go to Google Cloud Console: https://console.cloud.google.com/")
    print("   - Navigate to IAM & Admin > Service Accounts")
    print("   - Find: dialogflow-bot@mira-chatbot-rsll.iam.gserviceaccount.com")
    print("   - DELETE ALL EXISTING KEYS")
    print("   - Create new key (JSON format)")
    print("   - Replace the current file")
    
    print("\n2. 🚀 ENABLE DIALOGFLOW API:")
    print("   - Go to APIs & Services > Library")
    print("   - Search for 'Dialogflow API'")
    print("   - Make sure it's enabled")
    
    print("\n3. 👤 CHECK SERVICE ACCOUNT PERMISSIONS:")
    print("   - Go to IAM & Admin > IAM")
    print("   - Add these roles to your service account:")
    print("     * Dialogflow API Admin")
    print("     * Dialogflow Console Agent Editor")
    print("     * Service Account Token Creator")
    
    print("\n4. 🤖 CREATE DIALOGFLOW AGENT:")
    print("   - Go to Dialogflow Console: https://dialogflow.cloud.google.com/")
    print("   - Create an agent if none exists")
    print("   - Add a simple greeting intent")
    
    print("\n5. 🔄 TEST AGAIN:")
    print("   - Run: python test_dialogflow_auth.py")
    print("   - If successful, start your server: python main.py")

def main():
    print("🚀 Dialogflow Setup Verification")
    print("=" * 60)
    
    checks = [
        ("Credentials File", check_credentials_file),
        ("Environment Variable", check_environment_variable),
        ("Google Auth Libraries", check_google_auth_libraries),
        ("Credentials Loading", check_credentials_loading),
        ("Dialogflow Client", check_dialogflow_client)
    ]
    
    results = []
    
    for check_name, check_func in checks:
        try:
            result = check_func()
            results.append((check_name, result))
        except Exception as e:
            print(f"   ❌ {check_name} check crashed: {e}")
            results.append((check_name, False))
    
    # Summary
    print("\n📊 VERIFICATION SUMMARY:")
    print("=" * 60)
    
    passed = 0
    for check_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"   {status} {check_name}")
        if result:
            passed += 1
    
    print(f"\n   Overall: {passed}/{len(results)} checks passed")
    
    if passed < len(results):
        print("\n❌ Some checks failed. Follow the next steps below:")
        provide_next_steps()
        return False
    else:
        print("\n✅ All checks passed! Your setup looks good.")
        print("   However, you may still need to:")
        print("   1. Regenerate the service account key")
        print("   2. Enable the Dialogflow API")
        print("   3. Set proper permissions")
        print("   4. Create a Dialogflow agent")
        provide_next_steps()
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
