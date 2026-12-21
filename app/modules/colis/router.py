
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.dependencies import get_db
from app.modules.colis.service import ColisService
from app.modules.colis.schemas import ColisCreate, ColisUpdate, ColisResponse

router = APIRouter(prefix="/colis", tags=["Colis"])


def get_colis_service(db: AsyncSession = Depends(get_db)):
    return ColisService(db)


@router.post("/", response_model=ColisResponse, status_code=status.HTTP_201_CREATED)
async def create_colis(
    data: ColisCreate,
    service: ColisService = Depends(get_colis_service)
):
    return await service.create_colis(data)


@router.get("/", response_model=list[ColisResponse])
async def get_colis_list(service: ColisService = Depends(get_colis_service)):
    return await service.get_all_colis()


@router.get("/client/{client_id}", response_model=list[ColisResponse])
async def get_colis_by_client(
    client_id: int,
    service: ColisService = Depends(get_colis_service)
):
    return await service.get_colis_by_client(client_id)


@router.get("/livreur/{livreur_id}", response_model=list[ColisResponse])
async def get_colis_by_livreur(
    livreur_id: int,
    service: ColisService = Depends(get_colis_service)
):
    return await service.get_colis_by_livreur(livreur_id)


@router.get("/zone/{zone_id}", response_model=list[ColisResponse])
async def get_colis_by_zone(
    zone_id: int,
    service: ColisService = Depends(get_colis_service)
):
    return await service.get_colis_by_zone(zone_id)


@router.get("/{colis_id}", response_model=ColisResponse)
async def get_colis(
    colis_id: int,
    service: ColisService = Depends(get_colis_service)
):
    try:
        return await service.get_colis(colis_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.put("/{colis_id}", response_model=ColisResponse)
async def update_colis(
    colis_id: int,
    data: ColisUpdate,
    service: ColisService = Depends(get_colis_service)
):
    try:
        return await service.update_colis(colis_id, data)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.delete("/{colis_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_colis(
    colis_id: int,
    service: ColisService = Depends(get_colis_service)
):
    try:
        await service.delete_colis(colis_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
