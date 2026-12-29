from fastapi import APIRouter, HTTPException, Response, status
from psycopg.errors import UniqueViolation
from sqlalchemy.exc import IntegrityError

from app.api.dependencies import CurrentUserId, UserServiceDep
from app.schemas import UserCreate, UserResponse, UserUpdate

router = APIRouter(prefix="/users", tags=["Users"])

def is_duplicate_email(exc:IntegrityError)->bool:
    return(
        isinstance(exc.orig, UniqueViolation) and exc.orig.diag.constraint_name == "ix_users_email"
    )
@router.post("", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def create_user(data: UserCreate, users: UserServiceDep):
    try:
        return await users.create_user(data)
    except ValueError as exc:
        if str(exc) == "User already exists":
            raise HTTPException(409, "Email already registered") from exc
        raise
    except IntegrityError as exc:
        if is_duplicate_email(exc):
            raise HTTPException(409, "Email already registered") from exc
        raise


@router.get("/me", response_model=UserResponse)
async def get_current_user(user_id: CurrentUserId, users: UserServiceDep):
    user = await users.get_user_by_id(user_id)
    if user is None:
        raise HTTPException(404, "User not found")
    return user


@router.patch("/me", response_model=UserResponse)
async def update_user(
    data: UserUpdate,
    user_id: CurrentUserId,
    users: UserServiceDep,
):
    try:
        return await users.update_user(user_id, data)
    except ValueError as exc:
        if str(exc) == "User does not exist":
            raise HTTPException(404, "User not found") from exc
        raise
    except IntegrityError as exc:
        if is_duplicate_email(exc):
            raise HTTPException(409, "Email already registered") from exc
        raise


@router.delete("/me", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(user_id: CurrentUserId, users: UserServiceDep) -> Response:
    try:
        await users.delete_user(user_id)
    except ValueError as exc:
        if str(exc) == "User does not exist":
            raise HTTPException(404, "User not found") from exc
        raise
    return Response(status_code=status.HTTP_204_NO_CONTENT)