
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from .models import Client


class ClientRepository:

    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(self, client_data: dict) -> Client:
        client = Client(**client_data)

        self.db.add(client)
        await self.db.commit()
        await self.db.refresh(client)

        return client

    async def get_by_id(self, client_id: int) -> Client | None:
        result = await self.db.execute(
            select(Client).where(Client.id == client_id)
        )
        return result.scalar_one_or_none()

    async def get_all(self) -> list[Client]:
        result = await self.db.execute(select(Client))
        return list(result.scalars().all())

    async def update(
        self,
        client_id: int,
        client_data: dict
    ) -> Client | None:

        client = await self.get_by_id(client_id)

        if client is None:
            return None

        for key, value in client_data.items():
            setattr(client, key, value)

        await self.db.commit()
        await self.db.refresh(client)

        return client

    async def delete(self, client_id: int) -> bool:
        client = await self.get_by_id(client_id)

        if client is None:
            return False

        await self.db.delete(client)
        await self.db.commit()

        return True
