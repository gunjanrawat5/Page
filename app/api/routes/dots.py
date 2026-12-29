import uuid
from datetime import date

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.api.dependencies import CurrentUserId, DotServiceDep
from app.schemas import DotEntryResponse, DotEntryUpsert

router = APIRouter(
    prefix="/pages/{page_id}/metrics/{metric_id}/dots",
    tags=["Dots"],
)

class DotValue(BaseModel):
    value: int

@router.get("",response_model=list[DotEntryResponse])
async def get_dots_by_metric(page_id:uuid.UUID,user_id:CurrentUserId,metric_id:uuid.UUID,dots:DotServiceDep):
    result = await dots.get_dots_by_metric(user_id,metric_id,page_id)
    if result is None:
        raise HTTPException(404,"Dot not found")
    return result

@router.get("/{day}", response_model=DotEntryResponse)
async def get_dot(
    page_id: uuid.UUID,
    metric_id: uuid.UUID,
    day: date,
    user_id: CurrentUserId,
    dots: DotServiceDep,
):
    result = await dots.get_dot(user_id, metric_id, page_id, day)
    if result is None:
        raise HTTPException(404, "Dot not found")
    return result

@router.patch("/{day}",response_model=DotEntryResponse)
async def upsert_dot(page_id:uuid.UUID,metric_id:uuid.UUID,day:date,data:DotValue,user_id:CurrentUserId,dots:DotServiceDep):
    entry = DotEntryUpsert(day=day,value=data.value)
    dot = await dots.upsert_dot(user_id,metric_id,page_id,entry)
    if dot is None:
        raise HTTPException(404,"Metric not found")
    return dot
