import uuid
from datetime import datetime,date
from pydantic import BaseModel, Field

class CellEntryUpsert(BaseModel):
    marked:bool
    day:date

class CellEntryResponse(BaseModel):
    id:uuid.UUID
    habit_id:uuid.UUID
    date:date
    marked:bool
    created_at:datetime
    updated_at:datetime

