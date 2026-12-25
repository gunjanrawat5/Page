import uuid
from datetime import datetime,date
from pydantic import BaseModel, ConfigDict, computed_field, field_validator
from calendar import monthrange

class PageCreate(BaseModel):
    month:date

class PageResponse(BaseModel):
    id:uuid.UUID
    month:date
    days:int
    created_at:datetime
    updated_at:datetime
