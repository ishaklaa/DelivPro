from fastapi import APIRouter, Depends, Query, status
from fastapi.responses import Response

from app.modules.zones.service import ZoneService
from app.modules.zones.dependencies import get_zone_service
from app.modules.zones.schemas import (
    ZoneCreate,
    ZoneUpdate,
    ZoneResponse
)
from app.core.pagination import PaginatedResponse


router = APIRouter(
    prefix="/zones",
    tags=["Zones"]
)


@router.post(
    "",
    response_model=ZoneResponse,
    status_code=status.HTTP_201_CREATED
)
def create_zone(
    data: ZoneCreate,
    service: ZoneService = Depends(get_zone_service)
):
    return service.create_zone(data)


@router.get(
    "",
    response_model=PaginatedResponse[ZoneResponse]
)
def get_zones(
    page: int = Query(default=1, ge=1),
    size: int = Query(default=10, ge=1, le=100),
    sort: str = Query(default="id"),
    q: str | None = Query(default=None),
    service: ZoneService = Depends(get_zone_service)
):
    return service.get_zones(
        page=page,
        size=size,
        sort=sort,
        q=q
    )


@router.get(
    "/{zone_id}",
    response_model=ZoneResponse
)
def get_zone(
    zone_id: int,
    service: ZoneService = Depends(get_zone_service)
):
    return service.get_zone(zone_id)


@router.put(
    "/{zone_id}",
    response_model=ZoneResponse
)
def update_zone(
    zone_id: int,
    data: ZoneUpdate,
    service: ZoneService = Depends(get_zone_service)
):
    return service.update_zone(zone_id, data)


@router.delete(
    "/{zone_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_zone(
    zone_id: int,
    service: ZoneService = Depends(get_zone_service)
):
    service.delete_zone(zone_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)