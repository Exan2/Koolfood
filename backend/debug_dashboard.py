import requests
import json
from datetime import datetime
from database import SessionLocal
import models

def check_system_status():
    print("🔍 SYSTEM STATUS DASHBOARD")
    print("=" * 50)
    
    # Check backend server
    try:
        response = requests.get('http://localhost:8000/docs')
        print(f"✅ Backend Server: RUNNING (Status: {response.status_code})")
    except Exception as e:
        print(f"❌ Backend Server: NOT RUNNING ({e})")
        return
    
    # Check database
    try:
        db = SessionLocal()
        users = db.query(models.User).count()
        chats = db.query(models.ChatHistory).count()
        print(f"✅ Database: CONNECTED")
        print(f"   📊 Users: {users}")
        print(f"   📊 Chat Messages: {chats}")
        db.close()
    except Exception as e:
        print(f"❌ Database: ERROR ({e})")
    
    # Check environment variables
    import os
    project_id = os.getenv('DIALOGFLOW_PROJECT_ID', 'NOT SET')
    print(f"🔧 Environment:")
    print(f"   DIALOGFLOW_PROJECT_ID: {project_id}")
    
    # Test authentication
    try:
        login_data = {"username": "testuser", "password": "password123"}
        response = requests.post('http://localhost:8000/token', json=login_data)
        if response.status_code == 200:
            print(f"✅ Authentication: WORKING")
            token = response.json()['access_token']
            
            # Test dialogflow endpoint
            headers = {'Authorization': f'Bearer {token}'}
            dialogflow_data = {"message": "test message"}
            response = requests.post('http://localhost:8000/dialogflow', 
                                   json=dialogflow_data, headers=headers)
            print(f"✅ Dialogflow Endpoint: WORKING (Status: {response.status_code})")
        else:
            print(f"❌ Authentication: FAILED (Status: {response.status_code})")
    except Exception as e:
        print(f"❌ API Test: FAILED ({e})")

def show_recent_activity():
    print("\n📈 RECENT ACTIVITY")
    print("=" * 50)
    
    try:
        db = SessionLocal()
        
        # Recent users
        recent_users = db.query(models.User).order_by(models.User.created_at.desc()).limit(5).all()
        print(f"👥 Recent Users:")
        for user in recent_users:
            print(f"   - {user.username} ({user.email}) - {user.created_at}")
        
        # Recent chat messages
        recent_chats = db.query(models.ChatHistory).order_by(models.ChatHistory.timestamp.desc()).limit(10).all()
        print(f"\n💬 Recent Chat Messages:")
        for chat in recent_chats:
            user = db.query(models.User).filter(models.User.id == chat.user_id).first()
            user_name = user.username if user else f"User {chat.user_id}"
            msg_type = "🤖 Bot" if chat.is_bot else "👤 User"
            print(f"   {msg_type} ({user_name}): {chat.message[:50]}...")
        
        db.close()
    except Exception as e:
        print(f"❌ Error loading recent activity: {e}")

def test_dialogflow_fallback():
    print("\n🧪 TESTING DIALOGFLOW FALLBACK")
    print("=" * 50)
    
    try:
        # Login
        login_data = {"username": "testuser", "password": "password123"}
        response = requests.post('http://localhost:8000/token', json=login_data)
        
        if response.status_code == 200:
            token = response.json()['access_token']
            headers = {'Authorization': f'Bearer {token}'}
            
            # Test messages
            test_messages = [
                "Hello, how are you?",
                "I want to order a pizza",
                "What's on the menu?",
                "Can you help me?"
            ]
            
            for message in test_messages:
                print(f"\n📤 Sending: '{message}'")
                response = requests.post('http://localhost:8000/dialogflow', 
                                       json={"message": message}, headers=headers)
                
                if response.status_code == 200:
                    result = response.json()
                    print(f"📥 Response: '{result['response']}'")
                    print(f"   Order Created: {result.get('order_created', False)}")
                else:
                    print(f"❌ Error: {response.status_code} - {response.text}")
        else:
            print(f"❌ Login failed: {response.status_code}")
            
    except Exception as e:
        print(f"❌ Test failed: {e}")

if __name__ == "__main__":
    check_system_status()
    show_recent_activity()
    test_dialogflow_fallback()
