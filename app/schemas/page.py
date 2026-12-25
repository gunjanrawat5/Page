import uuid
from datetime import datetime,date
from pydantic import BaseModel, ConfigDict, computed_field, field_validator
from calendar import monthrange

class PageCreate(BaseModel):
    month:date

class PageResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    month: date
    created_at: datetime
    updated_at: datetime

    @computed_field
    @property
    def days(self) -> int:
        return monthrange(self.month.year, self.month.month)[1]
