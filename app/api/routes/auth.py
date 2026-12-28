from fastapi import APIRouter,Depends,HTTPException
from app.schemas.auth import LoginRequest,TokenResponse
from app.service.auth import AuthService
from app.api.dependencies import get_auth_service

router = APIRouter(prefix="/auth",tags=["Auth"])

@router.post("/login",response_model=TokenResponse)
async def login(
    credentials:LoginRequest,
    auth_service:AuthService = Depends(get_auth_service)
):
    result = await auth_service.login(credentials.email,credentials.password)
    if not result:
        raise HTTPException(status_code=401,detail="Invalid credentials")

    return result