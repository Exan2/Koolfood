from sqlalchemy import Column , Integer , String , Text , Boolean , DateTime , JSON , Enum , ForeignKey
from database import Base 
from datetime import datetime

class User(Base):
    __tablename__ ="users" 

    id = Column( Integer , primary_key=True, index=True)    
    username = Column(String(50)    , unique=True , index=True)
    email = Column(String (50) , unique=True, index=True)
    password = Column(String(100))
    created_at = Column(DateTime , default=datetime.utcnow)

class ChatHistory(Base):
    __tablename__ ="chat_history"

    id = Column(Integer , primary_key=True, index=True)
    user_id = Column(Integer , ForeignKey("users.id"))
    message = Column(Text)
    is_bot = Column(Boolean)
    timestamp = Column(DateTime ,default= datetime.utcnow)

class Order(Base):
    __tablename__ ="orders"
    
    id = Column(Integer , primary_key=True , index=True)
    user_id = Column(Integer , ForeignKey("users.id"))
    order_details = Column(JSON)
    order_type = Column(Enum('normal' , 'truck'))
    status = Column(Enum('pending','preparing','ready','delivered'), default='pending')
    created_at = Column(DateTime , default= datetime.utcnow)