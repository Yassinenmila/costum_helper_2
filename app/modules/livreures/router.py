
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.dependencies import get_db
from app.modules.livreures.service import LivreurService
from app.modules.livreures.schemas import LivreurCreate, LivreurUpdate, LivreurResponse

router = APIRouter(prefix="/livreurs", tags=["Livreurs"])


def get_livreur_service(db: AsyncSession = Depends(get_db)):
    return LivreurService(db)


@router.post("/", response_model=LivreurResponse, status_code=status.HTTP_201_CREATED)
async def create_livreur(
    data: LivreurCreate,
    service: LivreurService = Depends(get_livreur_service)
):
    return await service.create_livreur(data)


@router.get("/", response_model=list[LivreurResponse])
async def get_livreurs(service: LivreurService = Depends(get_livreur_service)):
    return await service.get_all_livreurs()


@router.get("/{livreur_id}", response_model=LivreurResponse)
async def get_livreur(
    livreur_id: int,
    service: LivreurService = Depends(get_livreur_service)
):
    try:
        return await service.get_livreur(livreur_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.put("/{livreur_id}", response_model=LivreurResponse)
async def update_livreur(
    livreur_id: int,
    data: LivreurUpdate,
    service: LivreurService = Depends(get_livreur_service)
):
    try:
        return await service.update_livreur(livreur_id, data)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.delete("/{livreur_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_livreur(
    livreur_id: int,
    service: LivreurService = Depends(get_livreur_service)
):
    try:
        await service.delete_livreur(livreur_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
