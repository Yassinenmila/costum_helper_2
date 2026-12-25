
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import NotFoundException
from .repository import ZoneRepository
from .mapper import zone_to_schema, zones_to_schema


class ZoneService:

    def __init__(self, db: AsyncSession):
        self.repository = ZoneRepository(db)

    async def create_zone(self, data):
        zone = await self.repository.create(
            data.model_dump()
        )

        return zone_to_schema(zone)

    async def get_zone(self, zone_id: int):
        zone = await self.repository.get_by_id(zone_id)

        if not zone:
            raise NotFoundException("Zone introuvable")

        return zone_to_schema(zone)

    async def get_all_zones(self):
        zones = await self.repository.get_all()

        return zones_to_schema(zones)

    async def update_zone(self, zone_id: int, data):
        zone = await self.repository.update(
            zone_id,
            data.model_dump(exclude_unset=True)
        )

        if not zone:
            raise NotFoundException("Zone introuvable")

        return zone_to_schema(zone)

    async def delete_zone(self, zone_id: int):
        deleted = await self.repository.delete(zone_id)

        if not deleted:
            raise NotFoundException("Zone introuvable")

        return True
