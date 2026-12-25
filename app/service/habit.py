from fastapi import Depends
from app.db.session import get_async_session
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
import uuid
from app.models import Habit, Page
from datetime import datetime
from zoneinfo import ZoneInfo
from app.service.page import PageService
from app.schemas import HabitCreate, HabitUpdate

class HabitService:
    def __init__(self,db: AsyncSession) -> None:
        self.db = db

    async def create_habit(self,user_id:uuid.UUID, page_id:uuid.UUID,data:HabitCreate)-> Habit | None:
        page = await PageService(self.db).get_page(user_id,page_id)
        if page is None:
            return None
        habit = Habit(
            page_id = page.id,
            heading = data.heading,
            position = data.position # type: ignore
        )
        self.db.add(habit)
        await self.db.commit()
        await self.db.refresh(habit)
        return habit

    async def get_habit(self,user_id:uuid.UUID,page_id:uuid.UUID, habit_id:uuid.UUID) -> Habit | None:
        page = await PageService(self.db).get_page(user_id,page_id)
        if page is None:
            return None
        stmt = select(Habit).join(Habit.page).where(Habit.id == habit_id, Habit.page_id == page_id, Page.user_id == user_id)
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def get_habits_by_page(self, user_id:uuid.UUID, page_id:uuid.UUID) -> list[Habit] | None:
        page = await PageService(self.db).get_page(user_id,page_id)
        if page is None:
            return None
        stmt = select(Habit).where(Habit.page_id == page.id).order_by(Habit.position)
        result = await self.db.execute(stmt)
        return list(result.scalars().all())

    async def update_habit(
    self,
    user_id: uuid.UUID,
    page_id: uuid.UUID,
    habit_id: uuid.UUID,
    data: HabitUpdate,
) -> Habit | None:
        habit = await self.get_habit(user_id, page_id, habit_id)
        if habit is None:
            return None

        if data.heading is not None:
            habit.heading = data.heading
        if data.position is not None:
            habit.position = data.position

        await self.db.commit()
        await self.db.refresh(habit)
        return habit  
