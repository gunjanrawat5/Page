import uuid

from fastapi import APIRouter, HTTPException, status

from app.api.dependencies import CurrentUserId, HabitServiceDep
from app.schemas import HabitCreate, HabitResponse, HabitUpdate

router = APIRouter(prefix="/pages/{page_id}/habits", tags=["Habits"])

@router.post("",response_model=HabitResponse,status_code=status.HTTP_201_CREATED)
async def create_habit(page_id:uuid.UUID,data:HabitCreate,user_id:CurrentUserId,habits:HabitServiceDep):
    habit = await habits.create_habit(user_id,page_id,data)
    if habit is None:
        raise HTTPException(404,"Page not found")
    return habit


@router.get("",response_model=list[HabitResponse])
async def get_habits_by_page(page_id:uuid.UUID,user_id:CurrentUserId,habits:HabitServiceDep):
    result = await habits.get_habits_by_page(user_id,page_id)
    if result is None:
        raise HTTPException(404,"Page not found")
    return result

@router.get("/{habit_id}",response_model=HabitResponse)
async def get_habit(page_id:uuid.UUID,habit_id:uuid.UUID,user_id:CurrentUserId,habits:HabitServiceDep):
    result = await habits.get_habit(user_id,page_id,habit_id)
    if result is None:
        raise HTTPException(404,"Habit not found")
    return result

@router.patch("/{habit_id}",response_model=HabitResponse)
async def update_habit(habit_id:uuid.UUID,page_id:uuid.UUID,user_id:CurrentUserId,data:HabitUpdate,habits:HabitServiceDep):
    habit = await habits.update_habit(user_id,page_id,habit_id,data)
    if habit is None:
        raise HTTPException(404,"Habit not found")
    return habit
