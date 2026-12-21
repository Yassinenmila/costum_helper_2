from .models import Livreur
from .schemas import LivreurResponse


def livreur_to_schema(livreur: Livreur) -> LivreurResponse:
    return LivreurResponse.model_validate(livreur)


def livreurs_to_schema(livreurs: list[Livreur]) -> list[LivreurResponse]:
    return [livreur_to_schema(livreur) for livreur in livreurs]