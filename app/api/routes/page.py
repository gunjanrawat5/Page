import uuid

from fastapi import APIRouter, HTTPException, Response, status
from psycopg.errors import UniqueViolation
from sqlalchemy.exc import IntegrityError

from app.api.dependencies import CurrentUserId, PageServiceDep, UserServiceDep
from app.schemas.page import PageCreate, PageResponse

router = APIRouter(prefix="/pages",tags=["Pages"])

@router.post("",response_model=PageResponse, status_code=status.HTTP_201_CREATED)
async def create_page(data:PageCreate,user_id:CurrentUserId,pages:PageServiceDep):
    if data.month.day !=1:
        raise HTTPException(422,"Month must be first day of the month")
    try:
        return await pages.create_page(user_id,data)
    except IntegrityError as exc:
        if (
            isinstance(exc.orig, UniqueViolation)
            and exc.orig.diag.constraint_name == "uq_page_user_month"
        ):
            raise HTTPException(409,"A page already exists for this month") from exc
        raise

@router.get("/current",response_model=PageResponse)
async def get_current_page(user_id:CurrentUserId,pages:PageServiceDep,users:UserServiceDep):
    user = await users.get_user_by_id(user_id)
    if user is None or not user.is_active:
        raise HTTPException(401,"Invalid credentials",headers={"WWW-Authenticate":"Bearer"})
    page = await pages.get_current_page(user_id,user.timezone)
    if page is None:
        raise HTTPException(404,"Page not found")
    return page

@router.get("", response_model=list[PageResponse])
async def get_all_pages(user_id: CurrentUserId, pages: PageServiceDep):
    return await pages.get_all_pages(user_id)

@router.get("/{page_id}", response_model=PageResponse)
async def get_page(page_id: uuid.UUID, user_id: CurrentUserId, pages: PageServiceDep):
    page = await pages.get_page(user_id, page_id)
    if page is None:
        raise HTTPException(404, "Page not found")
    return page

@router.delete("/{page_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_page(
    page_id: uuid.UUID, user_id: CurrentUserId, pages: PageServiceDep
) -> Response:
    if not await pages.delete_page(user_id, page_id):
        raise HTTPException(404, "Page not found")
    return Response(status_code=status.HTTP_204_NO_CONTENT)