
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from .models import Livreur


class LivreurRepository:

    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(self, livreur_data: dict) -> Livreur:
        livreur = Livreur(**livreur_data)

        self.db.add(livreur)
        await self.db.commit()
        await self.db.refresh(livreur)

        return livreur

    async def get_by_id(self, livreur_id: int) -> Livreur | None:
        result = await self.db.execute(
            select(Livreur).where(Livreur.id == livreur_id)
        )
        return result.scalar_one_or_none()

    async def get_all(self) -> list[Livreur]:
        result = await self.db.execute(select(Livreur))
        return list(result.scalars().all())

    async def update(
        self,
        livreur_id: int,
        livreur_data: dict
    ) -> Livreur | None:

        livreur = await self.get_by_id(livreur_id)

        if livreur is None:
            return None

        for key, value in livreur_data.items():
            setattr(livreur, key, value)

        await self.db.commit()
        await self.db.refresh(livreur)

        return livreur

    async def delete(self, livreur_id: int) -> bool:
        livreur = await self.get_by_id(livreur_id)

        if livreur is None:
            return False

        await self.db.delete(livreur)
        await self.db.commit()

        return True
