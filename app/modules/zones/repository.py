
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.zones.models import Zone


class ZoneRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, zone_id: int) -> Zone | None:
        return self.db.get(Zone, zone_id)

    def get_all(self) -> list[Zone]:
        statement = select(Zone)
        return list(self.db.scalars(statement).all())

    def create(self, zone_data: dict) -> Zone:
        zone = Zone(**zone_data)
        self.db.add(zone)
        self.db.flush()
        return zone

    def update(self, zone: Zone, zone_data: dict) -> Zone:
        for key, value in zone_data.items():
            setattr(zone, key, value)
        self.db.flush()
        return zone

    def delete(self, zone: Zone) -> None:
        self.db.delete(zone)
        self.db.flush()
