from .models import Destinataire
from .schemas import DestinataireResponse


def destinataire_to_schema(
    destinataire: Destinataire
) -> DestinataireResponse:
    return DestinataireResponse.model_validate(destinataire)


def destinataires_to_schema(
    destinataires: list[Destinataire]
) -> list[DestinataireResponse]:
    return [
        destinataire_to_schema(destinataire)
        for destinataire in destinataires
    ]