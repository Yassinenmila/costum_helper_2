
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from .models import Destinataire


class DestinataireRepository:

    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(self, destinataire_data: dict) -> Destinataire:
        destinataire = Destinataire(**destinataire_data)

        self.db.add(destinataire)
        await self.db.commit()
        await self.db.refresh(destinataire)

        return destinataire

    async def get_by_id(
        self,
        destinataire_id: int
    ) -> Destinataire | None:

        result = await self.db.execute(
            select(Destinataire).where(
                Destinataire.id == destinataire_id
            )
        )

        return result.scalar_one_or_none()

    async def get_all(self) -> list[Destinataire]:
        result = await self.db.execute(select(Destinataire))
        return list(result.scalars().all())

    async def update(
        self,
        destinataire_id: int,
        destinataire_data: dict
    ) -> Destinataire | None:

        destinataire = await self.get_by_id(destinataire_id)

        if destinataire is None:
            return None

        for key, value in destinataire_data.items():
            setattr(destinataire, key, value)

        await self.db.commit()
        await self.db.refresh(destinataire)

        return destinataire

    async def delete(self, destinataire_id: int) -> bool:
        destinataire = await self.get_by_id(destinataire_id)

        if destinataire is None:
            return False

        await self.db.delete(destinataire)
        await self.db.commit()

        return True
