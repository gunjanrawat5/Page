from fastapi import APIRouter

from app.api.routes.auth import router as auth_router
from app.api.routes.page import router as page_router
from app.api.routes.habit import router as habit_router
from app.api.routes.metric import router as metric_router
from app.api.routes.cell import router as cell_router
from app.api.routes.dots import router as dot_router
from app.api.routes.user import router as user_router
api_router = APIRouter()

api_router.include_router(user_router)
api_router.include_router(auth_router)
api_router.include_router(page_router)
api_router.include_router(habit_router)
api_router.include_router(metric_router)
api_router.include_router(cell_router)
api_router.include_router(dot_router)



