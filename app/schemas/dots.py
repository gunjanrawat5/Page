import uuid
from datetime import datetime,date
from pydantic import BaseModel, Field

class DotEntryUpsert(BaseModel):
    value:int
    day:date

class DotEntryResponse(BaseModel):
    id:uuid.UUID
    metric_id:uuid.UUID
    day:date
    value:int
    created_at:datetime
    updated_at:datetime

