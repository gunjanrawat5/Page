from fastapi import Depends
from app.db.session import get_async_session
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
import uuid
from app.models import Metric, Page

from app.service.page import PageService
from app.schemas import MetricUpdate,MetricCreate

class MetricService:
    def __init__(self,db:AsyncSession):
        self.db = db

    async def create_metric(self,user_id:uuid.UUID,page_id:uuid.UUID,data:MetricCreate)->Metric | None:
        page = await PageService(self.db).get_page(user_id,page_id)
        if page is None:
            return None
        metric = Metric(
            heading = data.heading,
            min_value = data.min_value, 
            max_value = data.max_value, 
            step = data.step,
            unit = data.unit,
            position = data.position,
            page_id = page.id
        )
        self.db.add(metric)
        await self.db.commit()
        await self.db.refresh(metric)
        return metric

    async def get_metric(self, user_id:uuid.UUID,page_id:uuid.UUID, metric_id:uuid.UUID) -> Metric | None:
        page = await PageService(self.db).get_page(user_id,page_id)
        if page is None:
            return None
        stmt = select(Metric).join(Metric.page).where(Metric.id == metric_id, Metric.page_id == page_id, Page.user_id == user_id)
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def get_metric_by_page(self,user_id:uuid.UUID,page_id:uuid.UUID)-> list[Metric] | None:
        page = await PageService(self.db).get_page(user_id,page_id)
        if page is None:
            return None
        stmt = select(Metric).where(Metric.page_id == Page.id).order_by(Metric.position)
        result = await self.db.execute(stmt)
        return list(result.scalars().all())

    async def update_metric(self,user_id:uuid.UUID,page_id:uuid.UUID,metric_id:uuid.UUID,
    data:MetricUpdate)-> Metric | None:
        metric = await self.get_metric(user_id,page_id,metric_id)
        if metric is None:
            return None

        if data.heading is not None:
            metric.heading = data.heading
        if data.position is not None:
            metric.position = data.position
        if data.unit is not None:
            metric.unit = data.unit
        if data.step is not None:
            metric.step = data.step
        if data.max_value is not None:
            metric.max_value = data.max_value
        if data.min_value is not None:
            metric.min_value = data.min_value
        
        await self.db.commit() 
        await self.db.refresh(metric)
        return metric
    
