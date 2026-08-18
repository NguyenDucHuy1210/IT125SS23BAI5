from fastapi import HTTPException, status

from models.models import RESOURCES
from schemas.schemas import ResourceCreate, ResourceUpdate


def get_all_resources(user: dict):
    if user["role"] == "admin":
        return RESOURCES

    return [
        resource
        for resource in RESOURCES
        if resource["is_published"]
    ]


def get_resource_by_id(resource_id: int, user: dict):
    resource = next(
        (
            item
            for item in RESOURCES
            if item["id"] == resource_id
        ),
        None,
    )

    if resource is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resource not found",
        )

    if user["role"] != "admin":
        if not resource["is_published"]:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Resource not found",
            )

    return resource


def create_resource(data: ResourceCreate, user: dict):
    new_id = max(
        [item["id"] for item in RESOURCES],
        default=0,
    ) + 1

    resource = {
        "id": new_id,
        "title": data.title,
        "description": data.description,
        "url": str(data.url),
        "owner": user["username"],
        "is_published": False,
    }

    RESOURCES.append(resource)

    return resource


def update_resource(
    resource_id: int,
    data: ResourceUpdate,
    user: dict,
):
    resource = next(
        (
            item
            for item in RESOURCES
            if item["id"] == resource_id
        ),
        None,
    )

    if resource is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resource not found",
        )

    if user["role"] != "admin":
        if resource["owner"] != user["username"]:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You do not own this resource",
            )

    if data.title is not None:
        resource["title"] = data.title

    if data.description is not None:
        resource["description"] = data.description

    if data.url is not None:
        resource["url"] = str(data.url)

    return resource


def delete_resource(resource_id: int):
    resource = next(
        (
            item
            for item in RESOURCES
            if item["id"] == resource_id
        ),
        None,
    )

    if resource is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resource not found",
        )

    RESOURCES.remove(resource)

    return resource


def publish_resource(resource_id: int):
    resource = next(
        (
            item
            for item in RESOURCES
            if item["id"] == resource_id
        ),
        None,
    )

    if resource is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resource not found",
        )

    resource["is_published"] = True

    return resource