#!/usr/bin/env python3
"""
Dialogflow Agent Setup and Test Script
"""

import os
import sys
from pathlib import Path
import json

# Add the current directory to Python path
sys.path.append(str(Path(__file__).parent))

from dialogflow_integration import detect_intent_text

def check_credentials():
    """Check if credentials file exists and is valid"""
    print("🔍 Checking credentials...")
    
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
        return True
        
    except Exception as e:
        print(f"   ❌ Error reading credentials: {e}")
        return False

def test_dialogflow_connection():
    """Test Dialogflow connection with detailed error reporting"""
    print("\n🧪 Testing Dialogflow Connection...")
    print("=" * 50)
    
    # Test parameters
    project_id = "mira-chatbot-rsll"
    session_id = "test-session-123"
    test_message = "Hello"
    
    print(f"📋 Test Parameters:")
    print(f"   Project ID: {project_id}")
    print(f"   Session ID: {session_id}")
    print(f"   Test Message: {test_message}")
    print()
    
    try:
        # Test the connection
        response = detect_intent_text(project_id, session_id, test_message)
        
        print("✅ SUCCESS: Dialogflow connection working!")
        print(f"📤 Response: {response.fulfillment_text}")
        print(f"🎯 Intent: {response.intent.display_name}")
        
        return True
        
    except Exception as e:
        print(f"❌ FAILED: Dialogflow connection failed!")
        print(f"   Error: {type(e).__name__}: {e}")
        return False

def provide_solutions():
    """Provide solutions based on the error"""
    print("\n🔧 SOLUTIONS TO TRY:")
    print("=" * 50)
    
    print("1. 🔑 REGENERATE SERVICE ACCOUNT KEY:")
    print("   - Go to Google Cloud Console: https://console.cloud.google.com/")
    print("   - Navigate to IAM & Admin > Service Accounts")
    print("   - Find: dialogflow-integration@mira-chatbot-rsll.iam.gserviceaccount.com")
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
    print("🚀 Dialogflow Setup and Test")
    print("=" * 50)
    
    # Check credentials
    if not check_credentials():
        print("\n❌ Credentials check failed!")
        provide_solutions()
        return False
    
    # Test connection
    if not test_dialogflow_connection():
        print("\n❌ Connection test failed!")
        provide_solutions()
        return False
    
    print("\n✅ Everything is working correctly!")
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
