from fastapi import Depends
from app.db.session import get_async_session
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
import uuid
from app.schemas import UserCreate,UserUpdate
from app.models import User
from app.core.security import hash_password

class UserService:
    def __init__(self,db:AsyncSession) -> None:
        self.db = db

    async def get_user_by_id(self,user_id:uuid.UUID) -> User | None:
        user = await self.db.get(User,user_id)
        if user is None:
            return None
        return user

    async def get_user_by_email(self,email:str) -> User | None:

        stmt = select(User).where(User.email == email)
        result = await self.db.execute(stmt)

        if result is None:
            return None
        return result.scalar_one_or_none()
    
    async def create_user(self,password_hash:str,data:UserCreate) -> User:
        existing_user = await self.get_user_by_email(data.email)
        if existing_user is not None:
            raise ValueError("User already exists")
        user = User(
            name = data.name,
            email = data.email,
            timezone = data.timezone,
            password_hash = hash_password(data.password)
        )
        self.db.add(user)
        await self.db.commit()
        await self.db.refresh(user)
        return user

    async def delete_user(self,user_id:uuid.UUID)-> bool:
        user = await self.get_user_by_id(user_id)
        if user is None:
            raise ValueError("User does not exist")
        await self.db.delete(user)
        await self.db.commit()
        return True

    async def update_user(self,user_id:uuid.UUID,data:UserUpdate) ->User | None:
        user = await self.get_user_by_id(user_id)
        if user is None:
            raise ValueError("User does not exist")
        if data.name is not None:
            user.name = data.name
        if data.email is not None:
            user.email = data.email
        if data.password is not None:
            user.password_hash = hash_password(data.password)
        if data.timezone is not None:
            user.timezone = data.timezone

        await self.db.commit()
        await self.db.refresh(user)
        return user
    


