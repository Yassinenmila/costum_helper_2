
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import NotFoundException
from .repository import LivreurRepository
from .mapper import livreur_to_schema, livreurs_to_schema


class LivreurService:

    def __init__(self, db: AsyncSession):
        self.repository = LivreurRepository(db)

    async def create_livreur(self, data):
        livreur = await self.repository.create(
            data.model_dump()
        )

        return livreur_to_schema(livreur)

    async def get_livreur(self, livreur_id: int):
        livreur = await self.repository.get_by_id(livreur_id)

        if not livreur:
            raise NotFoundException("Livreur introuvable")

        return livreur_to_schema(livreur)

    async def get_all_livreurs(self):
        livreurs = await self.repository.get_all()

        return livreurs_to_schema(livreurs)

    async def update_livreur(self, livreur_id: int, data):
        livreur = await self.repository.update(
            livreur_id,
            data.model_dump(exclude_unset=True)
        )

        if not livreur:
            raise NotFoundException("Livreur introuvable")

        return livreur_to_schema(livreur)

    async def delete_livreur(self, livreur_id: int):
        deleted = await self.repository.delete(livreur_id)

        if not deleted:
            raise NotFoundException("Livreur introuvable")

        return True
