import uuid
from datetime import date

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.api.dependencies import CellServiceDep, CurrentUserId
from app.schemas import CellEntryResponse, CellEntryUpsert

router = APIRouter(
    prefix="/pages/{page_id}/habits/{habit_id}/cells",
    tags=["Cells"],
)

class CellMark(BaseModel):
    marked:bool

@router.get("",response_model=list[CellEntryResponse])
async def get_cells_by_habit(page_id:uuid.UUID,habit_id:uuid.UUID,user_id:CurrentUserId, cells:CellServiceDep):
    result = await cells.get_cells_by_habit(user_id=user_id,habit_id=habit_id,page_id=page_id)
    if result is None:
        raise HTTPException(404,"Habit not found")
    return result

@router.get("/{day}",response_model=CellEntryResponse)
async def get_cell(page_id:uuid.UUID,habit_id:uuid.UUID,day:date,user_id:CurrentUserId,cells:CellServiceDep):
    cell = await cells.get_cell(user_id,page_id,habit_id,day)
    if cell is None:
        raise HTTPException(404,"Cell not found")
    return cell

@router.put("/{day}",response_model=CellEntryResponse)
async def upsert_cell(page_id:uuid.UUID,habit_id:uuid.UUID,day:date,data:CellMark,user_id:CurrentUserId,cells:CellServiceDep):
    cell = await cells.upsert_cell(user_id,habit_id,page_id,data=CellEntryUpsert(day=day,marked=data.marked))
    if cell is None:
        raise HTTPException(404,"Habit not found")
    return cell