from app.core.security import (verify_password,create_access_token)
from app.service.user import UserService

class AuthService:

    def __init__(self,user_service:UserService) -> None:
        self.user_service = user_service

    async def authenticate_user(self,email:str,password:str):
        user = await self.user_service.get_user_by_email(email)
        if user is None or not user.is_active:
            return None
        if not verify_password(password,user.password_hash):
            return None
        return user

    async def login(self,email:str,password:str):
        user = await self.authenticate_user(email,password)
        if not user:
            return None
        return {
            "access_token":create_access_token(str(user.id)), "token_type":"bearer"
        }


    
    