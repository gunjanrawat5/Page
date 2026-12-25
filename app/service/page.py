from fastapi import Depends
from app.db.session import get_async_session
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
import uuid
from app.schemas import PageCreate
from app.models import Page
from datetime import datetime
from zoneinfo import ZoneInfo

class PageService:
    def __init__(self,db:AsyncSession) -> None:
        self.db = db

    async def create_page(self, user_id:uuid.UUID, data:PageCreate)->Page:
        page = Page(
            user_id = user_id,
            month = data.month
        )
        self.db.add(page)
        await self.db.commit()
        await self.db.refresh(page)
        return page

    async def get_page(self,user_id:uuid.UUID,page_id:uuid.UUID)->Page | None:
        statement = select(Page).where(
            Page.user_id == user_id,
            Page.id == page_id
        )
        result = await self.db.execute(statement)
        return result.scalar_one_or_none()

    async def get_current_page(self,user_id:uuid.UUID,timezone:str)->Page | None:
        month = datetime.now(ZoneInfo(timezone)).date().replace(day=1)
        statement = select(Page).where(Page.user_id == user_id,
        Page.month == month,                        )
        result = await self.db.execute(statement)
        return result.scalar_one_or_none()


    async def get_all_pages(self,user_id)-> list[Page] | None:
        statement = select(Page).where(Page.user_id == user_id).order_by(Page.month.desc())
        result = await self.db.execute(statement)
        return list(result.scalars().all())

    async def delete_page(self,user_id,page_id) -> bool:
        page = await self.get_page(user_id,page_id)
        if page is None:
            return False
        await self.db.delete(page)
        await self.db.commit()
        return True
    
    