#!/usr/bin/env python3
"""
Quick Fix for Dialogflow Authentication
"""

import os
import json
import webbrowser
from pathlib import Path

def check_current_credentials():
    """Check the current credentials file"""
    print("🔍 Checking Current Credentials...")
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
        
        return True
        
    except Exception as e:
        print(f"   ❌ Error reading credentials: {e}")
        return False

def provide_regeneration_steps():
    """Provide step-by-step instructions to regenerate the service account key"""
    print("\n🔧 STEP-BY-STEP SOLUTION:")
    print("=" * 50)
    
    print("1. 🌐 OPEN GOOGLE CLOUD CONSOLE:")
    print("   Click the link below to open Google Cloud Console:")
    print("   https://console.cloud.google.com/")
    
    # Try to open the browser
    try:
        webbrowser.open("https://console.cloud.google.com/")
        print("   ✅ Browser opened automatically")
    except:
        print("   📋 Please manually open: https://console.cloud.google.com/")
    
    print("\n2. 🎯 SELECT YOUR PROJECT:")
    print("   - In the top navigation bar, click on the project dropdown")
    print("   - Select: mira-chatbot-rsll")
    
    print("\n3. 👤 GO TO SERVICE ACCOUNTS:")
    print("   - In the left sidebar, click 'IAM & Admin'")
    print("   - Click 'Service Accounts'")
    print("   - Find: dialogflow-integration@mira-chatbot-rsll.iam.gserviceaccount.com")
    print("   - Click on the service account name")
    
    print("\n4. 🔑 REGENERATE THE KEY:")
    print("   - Click on the 'Keys' tab")
    print("   - If there are existing keys, delete them first")
    print("   - Click 'Add Key' > 'Create new key'")
    print("   - Choose 'JSON' format")
    print("   - Click 'Create'")
    print("   - The file will download automatically")
    
    print("\n5. 📁 REPLACE THE FILE:")
    print("   - Move the downloaded file to: backend/")
    print("   - Rename it to: mira-chatbot-rsll-be1e9d228d0f.json")
    print("   - Replace the existing file")
    
    print("\n6. 🧪 TEST THE FIX:")
    print("   - Run: python test_dialogflow_connection.py")
    print("   - If successful, start your server: python main.py")

def check_permissions():
    """Check if the service account has the right permissions"""
    print("\n🔍 CHECKING PERMISSIONS:")
    print("=" * 50)
    
    print("Make sure your service account has these roles:")
    print("   ✅ Dialogflow API Admin")
    print("   ✅ Dialogflow Console Agent Editor")
    print("   ✅ Service Account Token Creator")
    print("   ✅ Service Account User")
    
    print("\nTo check/update permissions:")
    print("1. Go to IAM & Admin > IAM")
    print("2. Find your service account")
    print("3. Click the edit (pencil) icon")
    print("4. Add the missing roles")

def check_dialogflow_agent():
    """Check if Dialogflow agent exists"""
    print("\n🤖 CHECKING DIALOGFLOW AGENT:")
    print("=" * 50)
    
    print("1. Go to Dialogflow Console:")
    print("   https://dialogflow.cloud.google.com/")
    
    try:
        webbrowser.open("https://dialogflow.cloud.google.com/")
        print("   ✅ Browser opened automatically")
    except:
        print("   📋 Please manually open: https://dialogflow.cloud.google.com/")
    
    print("\n2. Select your project: mira-chatbot-rsll")
    print("3. Check if an agent exists")
    print("4. If no agent exists, create one:")
    print("   - Click 'Create Agent'")
    print("   - Name: Food Ordering Bot")
    print("   - Default language: English")
    print("   - Time zone: Your timezone")
    print("   - Click 'Create'")

def main():
    print("🚀 Dialogflow Authentication Fix")
    print("=" * 50)
    
    # Check current credentials
    check_current_credentials()
    
    # Provide regeneration steps
    provide_regeneration_steps()
    
    # Check permissions
    check_permissions()
    
    # Check Dialogflow agent
    check_dialogflow_agent()
    
    print("\n" + "=" * 50)
    print("🎯 FOLLOW THESE STEPS TO FIX DIALOGFLOW!")
    print("After completing the steps, run:")
    print("   python test_dialogflow_connection.py")

if __name__ == "__main__":
    main()
