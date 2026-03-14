from pydantic import BaseModel, Field, EmailStr
from datetime import datetime
import uuid

class User(BaseModel):
    id: str = str(uuid.uuid4())
    username: str
    email: str
    role: str = "analyst"
    created_at: datetime = datetime.utcnow()

class UserCreate(BaseModel):
    username: str = Field(..., min_length=3, max_length=20)
    email: EmailStr
    password: str = Field(..., min_length=8, max_length=72)

class UserLogin(BaseModel):
    username: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str
