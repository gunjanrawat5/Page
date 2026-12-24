import uuid
from datetime import datetime,date
from pydantic import BaseModel, Field

class MetricCreate(BaseModel):
    heading:str
    min_value:int
    max_value:int
    step:int
    unit:str
    position:int

class MetricUpdate(BaseModel):
    heading:str | None = None
    min_value:int | None = None
    max_value:int | None = None
    step:int | None = None
    unit:str | None = None
    position:int | None = None

class MetricResponse(BaseModel):
    id:uuid.UUID
    page_id:uuid.UUID
    heading:str
    min_value:int
    max_value:int
    step:int
    unit:str
    position:int

