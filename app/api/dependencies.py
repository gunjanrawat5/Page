import uuid
from typing import Annotated

from app.db.session import AsyncSession,get_async_session
from fastapi import Depends,HTTPException
from fastapi.security import HTTPBearer
from fastapi.security import HTTPAuthorizationCredentials
from jwt.exceptions import InvalidTokenError
from app.core.security import decode_access_token
from app.service import DotService,UserService,AuthService,CellService,MetricService,PageService,HabitService


bearer_scheme = HTTPBearer(auto_error=False)

DbSession = Annotated[AsyncSession, Depends(get_async_session)]


def get_user_service(
    db: DbSession
) -> UserService:
    return UserService(db)


UserServiceDep = Annotated[UserService, Depends(get_user_service)]


async def get_current_user_id(
    credentials: Annotated[HTTPAuthorizationCredentials | None, Depends(bearer_scheme)],
    user_service: UserServiceDep,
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


CurrentUserId = Annotated[uuid.UUID, Depends(get_current_user_id)]


def get_auth_service(
    user_service: UserServiceDep
) -> AuthService:
    return AuthService(user_service)


def get_page_service(db: DbSession) -> PageService:
    return PageService(db)


def get_habit_service(db: DbSession) -> HabitService:
    return HabitService(db)


def get_metric_service(db: DbSession) -> MetricService:
    return MetricService(db)


def get_dots_service(db: DbSession) -> DotService:
    return DotService(db)


def get_cell_service(db: DbSession) -> CellService:
    return CellService(db)

AuthServiceDep = Annotated[AuthService, Depends(get_auth_service)]
PageServiceDep = Annotated[PageService, Depends(get_page_service)]
HabitServiceDep = Annotated[HabitService, Depends(get_habit_service)]
MetricServiceDep = Annotated[MetricService, Depends(get_metric_service)]
DotServiceDep = Annotated[DotService, Depends(get_dots_service)]
CellServiceDep = Annotated[CellService, Depends(get_cell_service)]
