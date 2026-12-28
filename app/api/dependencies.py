import uuid

from app.db.session import AsyncSession,get_async_session
from app.service.user import UserService
from app.service.auth import AuthService
from fastapi import Depends,HTTPException
from fastapi.security import HTTPBearer
from fastapi.security import HTTPAuthorizationCredentials
from jwt.exceptions import InvalidTokenError
from app.core.security import decode_access_token


bearer_scheme = HTTPBearer(auto_error=False)

def get_user_service(
    db: AsyncSession = Depends(get_async_session)
) -> UserService:
    return UserService(db)


async def get_current_user_id(
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer_scheme),
    user_service: UserService = Depends(get_user_service),
) -> uuid.UUID:
    unauthorized = HTTPException(
        status_code=401,
        detail="Invalid or expired credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )

    if credentials is None:
        raise unauthorized

    try:
        user_id = uuid.UUID(decode_access_token(credentials.credentials))
    except (InvalidTokenError, ValueError):
        raise unauthorized from None

    user = await user_service.get_user_by_id(user_id)
    if user is None or not user.is_active:
        raise unauthorized

    return user_id


def get_auth_service(
    user_service: UserService = Depends(get_user_service)
) -> AuthService:
    return AuthService(user_service)