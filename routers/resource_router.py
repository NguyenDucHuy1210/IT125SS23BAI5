from fastapi import APIRouter, Depends

from dependencies.authentication import get_current_user
from dependencies.authorization import require_admin
from schemas.schemas import (
    ResourceCreate,
    ResourceResponse,
    ResourceUpdate,
)
from services.resource_service import (
    create_resource,
    delete_resource,
    get_all_resources,
    get_resource_by_id,
    publish_resource,
    update_resource,
)


router = APIRouter(
    prefix="/resources",
    tags=["Resources"],
)


@router.get(
    "",
    response_model=list[ResourceResponse],
)
def get_resources(
    current_user: dict = Depends(get_current_user),
):
    return get_all_resources(current_user)


@router.get(
    "/{resource_id}",
    response_model=ResourceResponse,
)
def get_resource(
    resource_id: int,
    current_user: dict = Depends(get_current_user),
):
    return get_resource_by_id(
        resource_id,
        current_user,
    )


@router.post(
    "",
    response_model=ResourceResponse,
)
def create_new_resource(
    data: ResourceCreate,
    current_user: dict = Depends(require_admin),
):
    return create_resource(
        data,
        current_user,
    )


@router.patch(
    "/{resource_id}",
    response_model=ResourceResponse,
)
def update_existing_resource(
    resource_id: int,
    data: ResourceUpdate,
    current_user: dict = Depends(get_current_user),
):
    return update_resource(
        resource_id,
        data,
        current_user,
    )


@router.patch(
    "/{resource_id}/publish",
    response_model=ResourceResponse,
)
def publish_existing_resource(
    resource_id: int,
    current_user: dict = Depends(require_admin),
):
    return publish_resource(resource_id)


@router.delete("/{resource_id}")
def delete_existing_resource(
    resource_id: int,
    current_user: dict = Depends(require_admin),
):
    delete_resource(resource_id)

    return {
        "message": "Resource deleted successfully",
        "deleted_by": current_user["username"],
    }