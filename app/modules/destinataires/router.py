
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.dependencies import get_db
from app.modules.destinataires.service import DestinataireService
from app.modules.destinataires.schemas import (
    DestinataireCreate,
    DestinataireUpdate,
    DestinataireResponse
)

router = APIRouter(prefix="/destinataires", tags=["Destinataires"])


def get_destinataire_service(db: AsyncSession = Depends(get_db)):
    return DestinataireService(db)


@router.post("/", response_model=DestinataireResponse, status_code=status.HTTP_201_CREATED)
async def create_destinataire(
    data: DestinataireCreate,
    service: DestinataireService = Depends(get_destinataire_service)
):
    return await service.create_destinataire(data)


@router.get("/", response_model=list[DestinataireResponse])
async def get_destinataires(
    service: DestinataireService = Depends(get_destinataire_service)
):
    return await service.get_all_destinataires()


@router.get("/{destinataire_id}", response_model=DestinataireResponse)
async def get_destinataire(
    destinataire_id: int,
    service: DestinataireService = Depends(get_destinataire_service)
):
    try:
        return await service.get_destinataire(destinataire_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.put("/{destinataire_id}", response_model=DestinataireResponse)
async def update_destinataire(
    destinataire_id: int,
    data: DestinataireUpdate,
    service: DestinataireService = Depends(get_destinataire_service)
):
    try:
        return await service.update_destinataire(destinataire_id, data)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.delete("/{destinataire_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_destinataire(
    destinataire_id: int,
    service: DestinataireService = Depends(get_destinataire_service)
):
    try:
        await service.delete_destinataire(destinataire_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
