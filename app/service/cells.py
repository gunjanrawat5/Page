from fastapi import Depends
from app.db.session import get_async_session
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
import uuid
from datetime import date
from app.models import Habit, Page,Cell
from app.service.habit import HabitService
from app.schemas import CellEntryUpsert

class CellService:
    def __init__(self, db: AsyncSession) -> None:
        self.db = db

    async def upsert_cell(self,user_id:uuid.UUID,habit_id:uuid.UUID, page_id:uuid.UUID, data:CellEntryUpsert) -> Cell | None:
        habit = await HabitService(self.db).get_habit(user_id,page_id,habit_id)
        if habit is None:
            return None
        cell = Cell(
            habit_id = habit.id,
            date = data.day,
            marked = data.marked
        )
        self.db.add(cell)
        await self.db.commit()
        await self.db.refresh(cell)
        return cell

    async def get_cell(self,user_id:uuid.UUID,page_id:uuid.UUID,habit_id:uuid.UUID,day:date)->Cell|None:
        habit = await HabitService(self.db).get_habit(user_id,page_id,habit_id)
        if habit is None:
            return None
        stmt = select(Cell).join(Cell.habit).where(Cell.habit_id == habit_id, Cell.date == day)
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def get_cells_by_habit(self,user_id:uuid.UUID,habit_id:uuid.UUID,page_id:uuid.UUID)-> list[Cell] | None:
        habit = await HabitService(self.db).get_habit(user_id,page_id,habit_id)
        if habit is None:
            return None
        stmt = select(Cell).where(Cell.habit_id == habit_id)
        result = await self.db.execute(stmt)
        return list(result.scalars().all())