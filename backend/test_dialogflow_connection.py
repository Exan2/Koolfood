#!/usr/bin/env python3
"""
Test script to verify Dialogflow connection and authentication
"""

import os
import sys
from pathlib import Path

# Add the current directory to Python path
sys.path.append(str(Path(__file__).parent))

from dialogflow_integration import detect_intent_text

def test_dialogflow_connection():
    print("🧪 Testing Dialogflow Connection...")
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

if __name__ == "__main__":
    success = test_dialogflow_connection()
    sys.exit(0 if success else 1)
