from .models import Colis
from .schemas import ColisResponse


def colis_to_schema(colis: Colis) -> ColisResponse:
    return ColisResponse.model_validate(colis)


def colis_to_schemas(colis_list: list[Colis]) -> list[ColisResponse]:
    return [colis_to_schema(colis) for colis in colis_list]