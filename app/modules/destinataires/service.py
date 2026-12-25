
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import NotFoundException
from .repository import DestinataireRepository
from .mapper import destinataire_to_schema, destinataires_to_schema


class DestinataireService:

    def __init__(self, db: AsyncSession):
        self.repository = DestinataireRepository(db)

    async def create_destinataire(self, data):
        destinataire = await self.repository.create(
            data.model_dump()
        )

        return destinataire_to_schema(destinataire)

    async def get_destinataire(self, destinataire_id: int):
        destinataire = await self.repository.get_by_id(
            destinataire_id
        )

        if not destinataire:
            raise NotFoundException("Destinataire introuvable")

        return destinataire_to_schema(destinataire)

    async def get_all_destinataires(self):
        destinataires = await self.repository.get_all()

        return destinataires_to_schema(destinataires)

    async def update_destinataire(self, destinataire_id: int, data):
        destinataire = await self.repository.update(
            destinataire_id,
            data.model_dump(exclude_unset=True)
        )

        if not destinataire:
            raise NotFoundException("Destinataire introuvable")

        return destinataire_to_schema(destinataire)

    async def delete_destinataire(self, destinataire_id: int):
        deleted = await self.repository.delete(destinataire_id)

        if not deleted:
            raise NotFoundException("Destinataire introuvable")

        return True
