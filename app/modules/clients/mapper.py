from .models import Client
from .schemas import ClientResponse


def client_to_schema(client: Client) -> ClientResponse:
    return ClientResponse.model_validate(client)


def clients_to_schema(clients: list[Client]) -> list[ClientResponse]:
    return [client_to_schema(client) for client in clients]