from google.cloud import dialogflow_v2 as dialogflow
from google.oauth2 import service_account
import os
from dotenv import load_dotenv
from pathlib import Path
import json


load_dotenv()

def detect_intent_text(project_id, session_id, text, language_code='en'):
    print(f"🔍 Dialogflow Request:")
    print(f"   Project ID: {project_id}")
    print(f"   Session ID: {session_id}")
    print(f"   User Message: {text}")
    print(f"   Language: {language_code}")
    
    try:
        # Try multiple authentication methods
        credentials = None
        
        # Method 1: Try environment variable first
        if os.getenv('GOOGLE_APPLICATION_CREDENTIALS'):
            credentials_path = os.getenv('GOOGLE_APPLICATION_CREDENTIALS')
            print(f"   🔑 Using credentials from environment: {credentials_path}")
            try:
                # Always include scopes for Dialogflow
                scopes = [
                    'https://www.googleapis.com/auth/cloud-platform',
                    'https://www.googleapis.com/auth/dialogflow'
                ]
                credentials = service_account.Credentials.from_service_account_file(
                    credentials_path,
                    scopes=scopes
                )
                print(f"   ✅ Environment credentials loaded successfully")
            except Exception as e:
                print(f"   ❌ Environment credentials failed: {e}")
                credentials = None
        
        # Method 2: Try local credentials file
        if not credentials:
            credentials_path = os.path.join(os.path.dirname(__file__), 'mira-chatbot-rsll-be1e9d228d0f.json')
            
            if not os.path.exists(credentials_path):
                print(f"   ❌ Credentials file not found: {credentials_path}")
                raise FileNotFoundError(f"Service account credentials file not found: {credentials_path}")
            
            print(f"   🔑 Using local credentials: {credentials_path}")
            
            # Load credentials with explicit scopes for Dialogflow
            scopes = [
                'https://www.googleapis.com/auth/cloud-platform',
                'https://www.googleapis.com/auth/dialogflow'
            ]
            
            credentials = service_account.Credentials.from_service_account_file(
                credentials_path,
                scopes=scopes
            )
            print(f"   ✅ Local credentials loaded successfully")
        
        print(f"   🔑 Service account email: {credentials.service_account_email}")
        print(f"   🔑 Scopes: {credentials.scopes}")
        
        # Ensure credentials are valid and not expired
        if credentials.expired:
            print(f"   ⚠️ Credentials expired, attempting to refresh...")
            try:
                credentials.refresh(None)
                print(f"   ✅ Credentials refreshed successfully")
            except Exception as e:
                print(f"   ❌ Credentials refresh failed: {e}")
                # Try to get new credentials
                print(f"   🔄 Attempting to get new credentials...")
                try:
                    credentials = service_account.Credentials.from_service_account_file(
                        credentials_path if 'credentials_path' in locals() else os.path.join(os.path.dirname(__file__), 'mira-chatbot-rsll-be1e9d228d0f.json'),
                        scopes=scopes
                    )
                    print(f"   ✅ New credentials loaded successfully")
                except Exception as e2:
                    print(f"   ❌ Failed to load new credentials: {e2}")
                    raise e
        
        # Create client with explicit credentials and project
        session_client = dialogflow.SessionsClient(credentials=credentials)
        session = session_client.session_path(project_id, session_id)
        
        text_input = dialogflow.TextInput(text=text, language_code=language_code)
        query_input = dialogflow.QueryInput(text=text_input)
        
        print(f"   ✅ Attempting to connect to Dialogflow...")
        response = session_client.detect_intent(session=session, query_input=query_input)
        print(f"   ✅ Dialogflow response received successfully!")
        return response.query_result
        
    except FileNotFoundError as e:
        print(f"   ❌ File Error: {e}")
        return create_fallback_response("Service account credentials not found. Please check the configuration.")
    except Exception as e:
        print(f"   ❌ Dialogflow Error: {type(e).__name__}: {e}")
        
        # Check if it's an authentication error
        if "ACCESS_TOKEN_EXPIRED" in str(e) or "401" in str(e) or "Unauthenticated" in str(e):
            print(f"   🔄 Authentication failed. Using fallback response...")
            print(f"   💡 This usually means the service account needs proper permissions or the API isn't enabled")
            print(f"   💡 Try running: python quick_fix_auth.py")
            return create_fallback_response("Authentication failed. Please check your Dialogflow credentials.")
        else:
            print(f"   🔄 Using fallback response...")
            return create_fallback_response("I'm sorry, I'm having trouble processing your request right now.")

def create_local_response(user_message):
    """Create a local response system for basic food ordering"""
    user_message = user_message.strip()
    
    # Greeting responses
    if any(word in user_message for word in ['hello', 'hi', 'hey', 'salem', 'salam']):
        return create_fallback_response("Hello! Welcome to our food ordering chatbot! 🍕🍔 How can I help you today? You can ask me to order food, check our menu, or track your order.")
    
    # Menu requests
    elif any(word in user_message for word in ['menu', 'food', 'what', 'available', 'options']):
        return create_fallback_response("Here's our delicious menu! 🍽️\n\n🍕 Pizzas: Margherita ($12), Pepperoni ($14), Vegetarian ($13)\n🍔 Burgers: Classic ($10), Cheeseburger ($11), Veggie ($9)\n🍟 Sides: French Fries ($5), Onion Rings ($6), Salad ($7)\n🥤 Drinks: Coke ($3), Sprite ($3), Water ($2)\n\nWhat would you like to order?")
    
    # Order requests
    elif any(word in user_message for word in ['order', 'buy', 'get', 'want', 'like']):
        return create_fallback_response("Great! I'd be happy to help you place an order! 🛒\n\nPlease tell me what you'd like to order. For example:\n- 'I want a pepperoni pizza'\n- 'Order me a cheeseburger and fries'\n- 'I'd like 2 margherita pizzas'")
    
    # Thank you responses
    elif any(word in user_message for word in ['thank', 'thanks', 'good', 'great', 'awesome']):
        return create_fallback_response("You're welcome! 😊 Is there anything else I can help you with?")
    
    # Goodbye responses
    elif any(word in user_message for word in ['bye', 'goodbye', 'see', 'later', 'exit']):
        return create_fallback_response("Thank you for using our food ordering service! 👋 Have a great day and enjoy your meal! 🍕")
    
    # Default response
    else:
        return create_fallback_response("I'm here to help you order delicious food! 🍕🍔 You can ask me about our menu, place an order, or just say hello. What would you like to do?")

def create_fallback_response(message):
    """Create a fallback response when Dialogflow is unavailable"""
    class MockResponse:
        def __init__(self, text):
            self.fulfillment_text = text
            self.intent = MockIntent()
            self.parameters = None
    
    class MockIntent:
        def __init__(self):
            self.display_name = "default"
    
    return MockResponse(message)

def create_order_from_intent(intent, parameters):
    order_details = {
        "items": [],
        "total": 0.0
    }
    
    if parameters:
        # Extract items from Dialogflow response
        items = parameters.fields['item'].list_value.values if 'item' in parameters.fields else []
        quantities = parameters.fields['quantity'].list_value.values if 'quantity' in parameters.fields else []
        
        for item, quantity in zip(items, quantities):
            order_details["items"].append({
                "name": item.string_value,
                "quantity": int(quantity.number_value) if quantity.HasField('number_value') else 1
            })
        
        # Calculate total (simplified)
        order_details["total"] = len(order_details["items"]) * 9.99  # Placeholder
    
    return order_details