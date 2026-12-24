import uuid
from datetime import datetime,date
from pydantic import BaseModel, Field

class PageCreate(BaseModel):
    title:str
    month:date

class PageUpdate(BaseModel):
    title:str

class PageResponse(BaseModel):
    id:uuid.UUID
    title:str
    month:date
    days:int
    created_at:datetime
    updated_at:datetime
