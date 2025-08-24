#!/usr/bin/env python3
"""
Quick Fix for Dialogflow Authentication Issues
"""

import os
import json
import subprocess
import sys
from pathlib import Path

def check_and_install_dependencies():
    """Check and install required dependencies"""
    print("📚 Checking Dependencies...")
    print("=" * 50)
    
    required_packages = [
        'google-auth',
        'google-cloud-dialogflow',
        'google-auth-oauthlib',
        'google-auth-httplib2'
    ]
    
    for package in required_packages:
        try:
            __import__(package.replace('-', '_'))
            print(f"   ✅ {package} is installed")
        except ImportError:
            print(f"   ❌ {package} is missing, installing...")
            try:
                subprocess.check_call([sys.executable, '-m', 'pip', 'install', package])
                print(f"   ✅ {package} installed successfully")
            except subprocess.CalledProcessError:
                print(f"   ❌ Failed to install {package}")
                return False
    
    return True

def regenerate_credentials():
    """Provide instructions to regenerate credentials"""
    print("\n🔑 REGENERATE SERVICE ACCOUNT KEY:")
    print("=" * 50)
    
    print("1. Go to Google Cloud Console: https://console.cloud.google.com/")
    print("2. Select project: mira-chatbot-rsll")
    print("3. Go to IAM & Admin > Service Accounts")
    print("4. Find: dialogflow-bot@mira-chatbot-rsll.iam.gserviceaccount.com")
    print("5. Click 'Keys' tab > 'Add Key' > 'Create new key' (JSON)")
    print("6. Download and replace: backend/mira-chatbot-rsll-be1e9d228d0f.json")
    
    # Check if we can open the browser
    try:
        import webbrowser
        webbrowser.open("https://console.cloud.google.com/iam-admin/serviceaccounts")
        print("   ✅ Browser opened to service accounts page")
    except:
        print("   📋 Please manually navigate to the service accounts page")

def check_api_enabled():
    """Check if Dialogflow API is enabled"""
    print("\n🚀 CHECK DIALOGFLOW API:")
    print("=" * 50)
    
    print("1. Go to APIs & Services > Library")
    print("2. Search for 'Dialogflow API'")
    print("3. Make sure it shows 'API enabled'")
    print("4. If not enabled, click 'Enable'")
    
    try:
        import webbrowser
        webbrowser.open("https://console.cloud.google.com/apis/library/dialogflow.googleapis.com")
        print("   ✅ Browser opened to Dialogflow API page")
    except:
        print("   📋 Please manually navigate to the Dialogflow API page")

def check_service_account_permissions():
    """Check service account permissions"""
    print("\n👤 CHECK SERVICE ACCOUNT PERMISSIONS:")
    print("=" * 50)
    
    print("Make sure your service account has these roles:")
    print("   ✅ Dialogflow API Admin")
    print("   ✅ Dialogflow Console Agent Editor")
    print("   ✅ Service Account Token Creator")
    print("   ✅ Service Account User")
    
    print("\nTo check/update permissions:")
    print("1. Go to IAM & Admin > IAM")
    print("2. Find: dialogflow-bot@mira-chatbot-rsll.iam.gserviceaccount.com")
    print("3. Click the edit (pencil) icon")
    print("4. Add the missing roles")
    
    try:
        import webbrowser
        webbrowser.open("https://console.cloud.google.com/iam-admin/iam")
        print("   ✅ Browser opened to IAM page")
    except:
        print("   📋 Please manually navigate to the IAM page")

def create_dialogflow_agent():
    """Create Dialogflow agent if it doesn't exist"""
    print("\n🤖 CREATE DIALOGFLOW AGENT:")
    print("=" * 50)
    
    print("1. Go to Dialogflow Console: https://dialogflow.cloud.google.com/")
    print("2. Select project: mira-chatbot-rsll")
    print("3. If no agent exists, create one:")
    print("   - Click 'Create Agent'")
    print("   - Name: Food Ordering Bot")
    print("   - Default language: English")
    print("   - Time zone: Your timezone")
    print("   - Click 'Create'")
    print("4. Add a simple greeting intent:")
    print("   - Go to Intents")
    print("   - Click 'Create Intent'")
    print("   - Name: greeting")
    print("   - Training phrases: 'hello', 'hi', 'hey'")
    print("   - Response: 'Hello! How can I help you today?'")
    
    try:
        import webbrowser
        webbrowser.open("https://dialogflow.cloud.google.com/")
        print("   ✅ Browser opened to Dialogflow Console")
    except:
        print("   📋 Please manually navigate to Dialogflow Console")

def test_fixed_authentication():
    """Test if authentication is fixed"""
    print("\n🧪 TESTING FIXED AUTHENTICATION:")
    print("=" * 50)
    
    print("After completing the steps above, run:")
    print("   python test_dialogflow_auth.py")
    print("\nOr test directly with:")
    print("   python -c \"from dialogflow_integration import detect_intent_text; print(detect_intent_text('mira-chatbot-rsll', 'test', 'hello'))\"")

def main():
    print("🚀 Quick Fix for Dialogflow Authentication")
    print("=" * 60)
    
    print("This script will help you fix the most common Dialogflow authentication issues.")
    print("Follow the steps below to resolve the 'ACCESS_TOKEN_EXPIRED' error.\n")
    
    # Check dependencies
    if not check_and_install_dependencies():
        print("\n❌ Failed to install required dependencies")
        return False
    
    # Provide all the fixes
    regenerate_credentials()
    check_api_enabled()
    check_service_account_permissions()
    create_dialogflow_agent()
    test_fixed_authentication()
    
    print("\n" + "=" * 60)
    print("🎯 FOLLOW ALL STEPS ABOVE TO FIX DIALOGFLOW!")
    print("After completing the steps, test with:")
    print("   python test_dialogflow_auth.py")
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
