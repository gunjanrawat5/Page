import uuid
from datetime import datetime,date
from pydantic import BaseModel, Field, EmailStr

class HabitCreate(BaseModel):
    heading:str
    position:int

class HabitUpdate(BaseModel):
    heading:str | None = None
    position:int | None = None

class HabitResponse(BaseModel):
    id:uuid.UUID
    page_id:uuid.UUID
    heading:str
    position:int
    created_at:datetime
    updated_at:datetime
