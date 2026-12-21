
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.dependencies import get_db
from app.modules.zones.service import ZoneService
from app.modules.zones.schemas import ZoneCreate, ZoneUpdate, ZoneResponse

router = APIRouter(prefix="/zones", tags=["Zones"])


def get_zone_service(db: AsyncSession = Depends(get_db)):
    return ZoneService(db)


@router.post("/", response_model=ZoneResponse, status_code=status.HTTP_201_CREATED)
async def create_zone(
    data: ZoneCreate,
    service: ZoneService = Depends(get_zone_service)
):
    return await service.create_zone(data)


@router.get("/", response_model=list[ZoneResponse])
async def get_zones(service: ZoneService = Depends(get_zone_service)):
    return await service.get_all_zones()


@router.get("/{zone_id}", response_model=ZoneResponse)
async def get_zone(
    zone_id: int,
    service: ZoneService = Depends(get_zone_service)
):
    try:
        return await service.get_zone(zone_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.put("/{zone_id}", response_model=ZoneResponse)
async def update_zone(
    zone_id: int,
    data: ZoneUpdate,
    service: ZoneService = Depends(get_zone_service)
):
    try:
        return await service.update_zone(zone_id, data)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.delete("/{zone_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_zone(
    zone_id: int,
    service: ZoneService = Depends(get_zone_service)
):
    try:
        await service.delete_zone(zone_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
