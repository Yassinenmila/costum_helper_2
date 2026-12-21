
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from .models import Zone


class ZoneRepository:

    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(self, zone_data: dict) -> Zone:
        zone = Zone(**zone_data)

        self.db.add(zone)
        await self.db.commit()
        await self.db.refresh(zone)

        return zone

    async def get_by_id(self, zone_id: int) -> Zone | None:
        result = await self.db.execute(
            select(Zone).where(Zone.id == zone_id)
        )
        return result.scalar_one_or_none()

    async def get_all(self) -> list[Zone]:
        result = await self.db.execute(select(Zone))
        return list(result.scalars().all())

    async def update(
        self,
        zone_id: int,
        zone_data: dict
    ) -> Zone | None:

        zone = await self.get_by_id(zone_id)

        if zone is None:
            return None

        for key, value in zone_data.items():
            setattr(zone, key, value)

        await self.db.commit()
        await self.db.refresh(zone)

        return zone

    async def delete(self, zone_id: int) -> bool:
        zone = await self.get_by_id(zone_id)

        if zone is None:
            return False

        await self.db.delete(zone)
        await self.db.commit()

        return True
