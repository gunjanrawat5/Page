from fastapi import APIRouter

from app.api.routes.auth import router as auth_router
from app.api.routes.page import router as page_router
from app.api.routes.habit import router as habit_router
api_router = APIRouter()

api_router.include_router(auth_router)
api_router.include_router(page_router)
api_router.include_router(habit_router)

