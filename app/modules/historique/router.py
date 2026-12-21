
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.dependencies import get_db
from app.modules.historique.service import HistoriqueService
from app.modules.historique.schemas import (
    HistoriqueCreate,
    HistoriqueResponse
)

router = APIRouter(prefix="/historiques", tags=["Historiques"])


def get_historique_service(db: AsyncSession = Depends(get_db)):
    return HistoriqueLivraisonService(db)


@router.post("/", response_model=HistoriqueResponse, status_code=status.HTTP_201_CREATED)
async def create_historique(
    data: HistoriqueCreate,
    service: HistoriqueLivraisonService = Depends(get_historique_service)
):
    return await service.create_historique(data)


@router.get("/", response_model=list[HistoriqueResponse])
async def get_historiques(
    service: HistoriqueLivraisonService = Depends(get_historique_service)
):
    return await service.get_all_historiques()


@router.get("/colis/{colis_id}", response_model=list[HistoriqueResponse])
async def get_historiques_by_colis(
    colis_id: int,
    service: HistoriqueLivraisonService = Depends(get_historique_service)
):
    return await service.get_historiques_by_colis(colis_id)


@router.get("/{historique_id}", response_model=HistoriqueResponse)
async def get_historique(
    historique_id: int,
    service: HistoriqueLivraisonService = Depends(get_historique_service)
):
    try:
        return await service.get_historique(historique_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
