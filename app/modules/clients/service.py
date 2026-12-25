
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import NotFoundException
from .repository import ClientRepository
from .mapper import client_to_schema, clients_to_schema


class ClientService:

    def __init__(self, db: AsyncSession):
        self.repository = ClientRepository(db)

    async def create_client(self, data):
        client = await self.repository.create(
            data.model_dump()
        )

        return client_to_schema(client)

    async def get_client(self, client_id: int):
        client = await self.repository.get_by_id(client_id)

        if not client:
            raise NotFoundException("Client introuvable")

        return client_to_schema(client)

    async def get_all_clients(self):
        clients = await self.repository.get_all()

        return clients_to_schema(clients)

    async def update_client(self, client_id: int, data):
        client = await self.repository.update(
            client_id,
            data.model_dump(exclude_unset=True)
        )

        if not client:
            raise NotFoundException("Client introuvable")

        return client_to_schema(client)

    async def delete_client(self, client_id: int):
        deleted = await self.repository.delete(client_id)

        if not deleted:
            raise NotFoundException("Client introuvable")

        return True
