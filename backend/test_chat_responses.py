#!/usr/bin/env python3
"""
Test script to verify chatbot responses
"""

import os
import sys
from pathlib import Path

# Add the current directory to Python path
sys.path.append(str(Path(__file__).parent))

from dialogflow_integration import detect_intent_text

def test_chat_responses():
    """Test various chat responses"""
    print("🧪 Testing Chatbot Responses...")
    print("=" * 50)
    
    # Test cases
    test_cases = [
        ("Hello", "Greeting"),
        ("Hi there", "Greeting"),
        ("Salam", "Greeting"),
        ("What's on the menu?", "Menu request"),
        ("Show me the food options", "Menu request"),
        ("I want to order", "Order request"),
        ("Can I buy a pizza?", "Order request"),
        ("Thank you", "Thank you"),
        ("Thanks a lot", "Thank you"),
        ("Goodbye", "Goodbye"),
        ("See you later", "Goodbye"),
        ("Random message", "Default response")
    ]
    
    project_id = "mira-chatbot-rsll"
    session_id = "test-session-123"
    
    for message, expected_type in test_cases:
        print(f"\n📝 Testing: '{message}' (Expected: {expected_type})")
        print("-" * 40)
        
        try:
            response = detect_intent_text(project_id, session_id, message)
            print(f"🤖 Response: {response.fulfillment_text}")
            
        except Exception as e:
            print(f"❌ Error: {e}")
    
    print("\n" + "=" * 50)
    print("✅ Chatbot response testing completed!")

if __name__ == "__main__":
    test_chat_responses()
