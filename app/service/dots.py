from fastapi import Depends
from app.db.session import get_async_session
from sqlalchemy import func, select
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.ext.asyncio import AsyncSession
import uuid
from datetime import date
from app.models import Dots
from app.service.metric import MetricService
from app.schemas import DotEntryUpsert

class DotService:
    def __init__(self,db:AsyncSession) -> None:
        self.db = db

    async def upsert_dot(self,user_id:uuid.UUID,metric_id:uuid.UUID,page_id:uuid.UUID,data:DotEntryUpsert)->Dots | None:
        metric = await MetricService(self.db).get_metric(user_id,page_id,metric_id)
        if metric is None:
            return None
        statement = insert(Dots).values(
            metric_id=metric.id,
            day=data.day,
            value=data.value,
        )
        statement = statement.on_conflict_do_update(
            constraint="uq_dot_metric_day",
            set_={"value": statement.excluded.value, "updated_at": func.now()},
        ).returning(Dots)
        result = await self.db.execute(
            statement, execution_options={"populate_existing": True}
        )
        dot = result.scalar_one()
        await self.db.commit()
        return dot

    async def get_dot(self,user_id:uuid.UUID,metric_id:uuid.UUID, page_id:uuid.UUID, day:date) -> Dots | None:
        metric = await MetricService(self.db).get_metric(user_id,page_id,metric_id)
        if metric is None:
            return None
        stmt = select(Dots).join(Dots.metric).where(Dots.metric_id == metric_id,Dots.day == day)
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def get_dots_by_metric(self,user_id:uuid.UUID,metric_id:uuid.UUID,page_id:uuid.UUID) -> list[Dots] | None:
        metric = await MetricService(self.db).get_metric(user_id,page_id,metric_id)
        if metric is None:
            return None
        stmt = select(Dots).where(Dots.metric_id == metric_id)
        result = await self.db.execute(stmt)
        return list(result.scalars().all())

    

