
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import NotFoundException
from .repository import HistoriqueRepository
from .mapper import historique_to_schema, historiques_to_schema


class HistoriqueService:

    def __init__(self, db: AsyncSession):
        self.repository = HistoriqueRepository(db)

    async def create_historique(self, data):
        historique = await self.repository.create(
            data.model_dump()
        )

        return historique_to_schema(historique)

    async def get_historique(self, historique_id: int):
        historique = await self.repository.get_by_id(
            historique_id
        )

        if not historique:
            raise NotFoundException("Historique introuvable")

        return historique_to_schema(historique)

    async def get_all_historiques(self):
        historiques = await self.repository.get_all()

        return historiques_to_schema(historiques)

    async def get_historiques_by_colis(self, colis_id: int):
        historiques = await self.repository.get_by_colis_id(
            colis_id
        )

        return historiques_to_schema(historiques)
