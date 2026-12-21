
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from .models import Colis


class ColisRepository:

    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(self, colis_data: dict) -> Colis:
        colis = Colis(**colis_data)

        self.db.add(colis)
        await self.db.commit()
        await self.db.refresh(colis)

        return colis

    async def get_by_id(self, colis_id: int) -> Colis | None:
        result = await self.db.execute(
            select(Colis).where(Colis.id == colis_id)
        )
        return result.scalar_one_or_none()

    async def get_all(self) -> list[Colis]:
        result = await self.db.execute(select(Colis))
        return list(result.scalars().all())

    async def get_by_client_id(self, client_id: int) -> list[Colis]:
        result = await self.db.execute(
            select(Colis).where(Colis.client_id == client_id)
        )
        return list(result.scalars().all())

    async def get_by_livreur_id(self, livreur_id: int) -> list[Colis]:
        result = await self.db.execute(
            select(Colis).where(Colis.livreur_id == livreur_id)
        )
        return list(result.scalars().all())

    async def get_by_zone_id(self, zone_id: int) -> list[Colis]:
        result = await self.db.execute(
            select(Colis).where(Colis.zone_id == zone_id)
        )
        return list(result.scalars().all())

    async def update(
        self,
        colis_id: int,
        colis_data: dict
    ) -> Colis | None:

        colis = await self.get_by_id(colis_id)

        if colis is None:
            return None

        for key, value in colis_data.items():
            setattr(colis, key, value)

        await self.db.commit()
        await self.db.refresh(colis)

        return colis

    async def delete(self, colis_id: int) -> bool:
        colis = await self.get_by_id(colis_id)

        if colis is None:
            return False

        await self.db.delete(colis)
        await self.db.commit()

        return True
