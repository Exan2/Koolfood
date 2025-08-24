from pydantic import BaseModel, EmailStr
from datetime import datetime

class UserBase(BaseModel):
    username: str
    email: EmailStr

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: int
    created_at: datetime

    class Config:
      from_attributes = True

class ChatMessage(BaseModel):
    user_id: int
    message: str
    is_bot: bool
    timestamp: datetime

class UserLogin(BaseModel):
    username: str
    password: str

class OrderBase(BaseModel):
    user_id: int
    order_details: dict
    order_type: str

class Order(OrderBase):
    id: int
    status: str
    created_at: datetime

    class Config:
        from_attributes = True