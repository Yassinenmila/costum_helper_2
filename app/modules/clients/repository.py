
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.clients.models import Client


class ClientRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, client_id: int) -> Client | None:
        return self.db.get(Client, client_id)

    def get_by_user_id(self, user_id: int) -> Client | None:
        statement = select(Client).where(Client.user_id == user_id)
        return self.db.scalar(statement)

    def get_all(self) -> list[Client]:
        statement = select(Client)
        return list(self.db.scalars(statement).all())

    def create(self, client_data: dict) -> Client:
        client = Client(**client_data)
        self.db.add(client)
        self.db.flush()
        return client

    def update(self, client: Client, client_data: dict) -> Client:
        for key, value in client_data.items():
            setattr(client, key, value)
        self.db.flush()
        return client

    def delete(self, client: Client) -> None:
        self.db.delete(client)
        self.db.flush()
