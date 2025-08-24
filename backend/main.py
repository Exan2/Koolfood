from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
import models, schemas
from datetime import datetime

from database import engine, get_db
from auth import authenticate_user, create_access_token, get_current_user, get_password_hash
from dialogflow_integration import  detect_intent_text, create_order_from_intent
import os

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# CORS setup    
origins = ["http://localhost:5173", "http://localhost:5174", "http://localhost:3000", "*"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# User registration
@app.post("/register", response_model=schemas.User)
def register_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.username == user.username).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Username already registered")
    hashed_password = get_password_hash(user.password)
    db_user = models.User(username=user.username, email=user.email, password=hashed_password)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

# User login
@app.post("/token")
def login_for_access_token(form_data: schemas.UserLogin, db: Session = Depends(get_db)):
    user = authenticate_user(db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token = create_access_token(data={"sub": user.username})
    return {"access_token": access_token, "token_type": "bearer"}

# Get current user
@app.get("/users/me", response_model=schemas.User)
def get_current_user_info(current_user: schemas.User = Depends(get_current_user)):
    return current_user

# Dialogflow integration
@app.post("/dialogflow")
async def dialogflow_interaction(request: dict, current_user: schemas.User = Depends(get_current_user), db: Session = Depends(get_db)):
    print(f"\n🚀 New Chat Request:")
    print(f"   User: {current_user.username} (ID: {current_user.id})")
    print(f"   Message: {request.get('message')}")
    project_id = "mira-chatbot-rsll"  # Use the actual project ID from the service account
    print(f"   Project ID: {project_id}")
    
    try:
        user_message = request.get("message")
        
        # Send to Dialogflow
        dialogflow_response = detect_intent_text(
            project_id,
            str(current_user.id),  # Use user ID as session ID
            user_message
        )
        
        # Save chat to DB
        user_chat = models.ChatHistory(
            user_id=current_user.id,
            message=user_message,
            is_bot=False
        )
        db.add(user_chat)
        
        bot_chat = models.ChatHistory(
            user_id=current_user.id,
            message=dialogflow_response.fulfillment_text,
            is_bot=True
        )
        db.add(bot_chat)
        db.commit()
        
        # Check if order intent was detected
        if dialogflow_response.intent.display_name == "order_food":
            order_details = create_order_from_intent(
                dialogflow_response.intent,
                dialogflow_response.parameters
            )
            order = models.Order(
                user_id=current_user.id,
                order_details=order_details,
                order_type="normal"
            )
            db.add(order)
            db.commit()
            
            # Here you would send the order to your kitchen system
            # (e.g., via WebSocket, API call, or message queue)
            
            return {
                "response": dialogflow_response.fulfillment_text,
                "order_created": True,
                "order_id": order.id
            }
        
        print(f"   📤 Sending response: {dialogflow_response.fulfillment_text}")
        return {
            "response": dialogflow_response.fulfillment_text,
            "order_created": False
        }
    except Exception as e:
        print(f"   ❌ Main endpoint error: {type(e).__name__}: {e}")
        return {
            "response": "I'm sorry, I'm having trouble processing your request right now. Please try again later.",
            "order_created": False
        }

# Order endpoints
@app.get("/orders", response_model=list[schemas.Order])
def get_user_orders(current_user: schemas.User = Depends(get_current_user), db: Session = Depends(get_db)):
    return db.query(models.Order).filter(models.Order.user_id == current_user.id).all()

@app.get("/chat_history", response_model=list[schemas.ChatMessage])
def get_chat_history(current_user: schemas.User = Depends(get_current_user), db: Session = Depends(get_db)):
    return db.query(models.ChatHistory).filter(models.ChatHistory.user_id == current_user.id).all()