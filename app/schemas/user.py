import uuid
from datetime import datetime
from pydantic import BaseModel, Field, EmailStr

class UserCreate(BaseModel):
    name:str
    email:EmailStr
    timezone: str
    password:str = Field(min_length=8, max_length=128)

class UserResponse(BaseModel):
    id: uuid.UUID
    name:str
    email: EmailStr
    timezone: str
    created_at: datetime
    updated_at: datetime

class UserUpdate(BaseModel):
    name:str | None = None
    email: EmailStr | None = None
    timezone: str | None = None
    password: str | None = Field(default=None, min_length=8,max_length=128)
    is_active: bool | None = None

