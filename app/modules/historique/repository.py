
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from .models import Historique


class HistoriqueRepository:

    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(
        self,
        historique_data: dict
    ) -> Historique:

        historique = Historique(**historique_data)

        self.db.add(historique)
        await self.db.commit()
        await self.db.refresh(historique)

        return historique

    async def get_by_id(
        self,
        historique_id: int
    ) -> Historique | None:

        result = await self.db.execute(
            select(Historique).where(
                Historique.id == historique_id
            )
        )

        return result.scalar_one_or_none()

    async def get_all(self) -> list[Historique]:
        result = await self.db.execute(
            select(Historique).order_by(
                Historique.date_changement.desc()
            )
        )

        return list(result.scalars().all())

    async def get_by_colis_id(
        self,
        colis_id: int
    ) -> list[Historique]:

        result = await self.db.execute(
            select(Historique)
            .where(Historique.colis_id == colis_id)
            .order_by(Historique.date_changement.desc())
        )

        return list(result.scalars().all())
