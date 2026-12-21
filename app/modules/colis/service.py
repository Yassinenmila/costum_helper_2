
from sqlalchemy.ext.asyncio import AsyncSession

from .repository import ColisRepository
from .mapper import colis_to_schema, colis_to_schemas


class ColisService:

    def __init__(self, db: AsyncSession):
        self.repository = ColisRepository(db)

    async def create_colis(self, data):
        colis_data = data.model_dump()

        poids = colis_data.get("poids")

        if poids is not None and poids <= 0:
            raise ValueError("Le poids doit être positif")

        colis_data.setdefault("statut", "CREE")
        colis_data.setdefault("priorite", "NORMALE")

        colis = await self.repository.create(colis_data)

        return colis_to_schema(colis)

    async def get_colis(self, colis_id: int):
        colis = await self.repository.get_by_id(colis_id)

        if not colis:
            raise ValueError("Colis introuvable")

        return colis_to_schema(colis)

    async def get_all_colis(self):
        colis_list = await self.repository.get_all()

        return colis_to_schemas(colis_list)

    async def get_colis_by_client(self, client_id: int):
        colis_list = await self.repository.get_by_client_id(client_id)

        return colis_to_schemas(colis_list)

    async def get_colis_by_livreur(self, livreur_id: int):
        colis_list = await self.repository.get_by_livreur_id(livreur_id)

        return colis_to_schemas(colis_list)

    async def get_colis_by_zone(self, zone_id: int):
        colis_list = await self.repository.get_by_zone_id(zone_id)

        return colis_to_schemas(colis_list)

    async def update_colis(self, colis_id: int, data):
        colis_data = data.model_dump(exclude_unset=True)

        poids = colis_data.get("poids")

        if poids is not None and poids <= 0:
            raise ValueError("Le poids doit être positif")

        colis = await self.repository.update(
            colis_id,
            colis_data
        )

        if not colis:
            raise ValueError("Colis introuvable")

        return colis_to_schema(colis)

    async def delete_colis(self, colis_id: int):
        deleted = await self.repository.delete(colis_id)

        if not deleted:
            raise ValueError("Colis introuvable")

        return True
