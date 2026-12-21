from .models import Historique
from .schemas import HistoriqueResponse


def historique_to_schema(
    historique: Historique
) -> HistoriqueResponse:
    return HistoriqueResponse.model_validate(historique)


def historiques_to_schema(
    historiques: list[Historique]
) -> list[HistoriqueResponse]:
    return [
        historique_to_schema(historique)
        for historique in historiques
    ]