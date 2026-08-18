from fastapi import Depends, HTTPException, status

from dependencies.authentication import get_current_user


def require_admin(
    current_user: dict = Depends(get_current_user),
):
    if current_user["role"] != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin permission required",
        )

    return current_user


def require_owner_or_admin(
    owner: str,
    current_user: dict,
):
    if current_user["role"] == "admin":
        return

    if owner != current_user["username"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You do not own this resource",
        )