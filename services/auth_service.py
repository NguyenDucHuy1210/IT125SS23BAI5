from datetime import datetime, timedelta, timezone

import jwt
from fastapi import HTTPException, status

from models.models import USERS
from schemas.schemas import LoginRequest


def authenticate_user(data: LoginRequest):
    user = USERS.get(data.username)

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password",
        )

    if user["password"] != data.password:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password",
        )

    if not user["is_active"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Account is locked",
        )

    return user


def create_token(
    username: str,
    role: str,
    secret_key: str,
    algorithm: str,
    expire_minutes: int,
):
    expire = datetime.now(timezone.utc) + timedelta(
        minutes=expire_minutes
    )

    payload = {
        "sub": username,
        "role": role,
        "exp": expire,
    }

    return jwt.encode(
        payload,
        secret_key,
        algorithm=algorithm,
    )