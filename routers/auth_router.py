from fastapi import APIRouter

from dependencies.authentication import settings
from schemas.schemas import LoginRequest, TokenResponse
from services.auth_service import (
    authenticate_user,
    create_token,
)


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"],
)


@router.post(
    "/login",
    response_model=TokenResponse,
)
def login(data: LoginRequest):
    user = authenticate_user(data)

    token = create_token(
        username=user["username"],
        role=user["role"],
        secret_key=settings.SECRET_KEY,
        algorithm=settings.ALGORITHM,
        expire_minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES,
    )

    return {
        "access_token": token,
        "token_type": "bearer",
    }