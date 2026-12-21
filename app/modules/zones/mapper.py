from .models import Zone
from .schemas import ZoneResponse


def zone_to_schema(zone: Zone) -> ZoneResponse:
    return ZoneResponse.model_validate(zone)


def zones_to_schema(zones: list[Zone]) -> list[ZoneResponse]:
    return [zone_to_schema(zone) for zone in zones]