
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.colis.models import Colis


class ColisRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, colis_id: int) -> Colis | None:
        return self.db.get(Colis, colis_id)

    def get_all(self) -> list[Colis]:
        statement = select(Colis)
        return list(self.db.scalars(statement).all())

    def get_by_client_id(self, client_id: int) -> list[Colis]:
        statement = select(Colis).where(Colis.client_id == client_id)
        return list(self.db.scalars(statement).all())

    def get_by_livreur_id(self, livreur_id: int) -> list[Colis]:
        statement = select(Colis).where(Colis.livreur_id == livreur_id)
        return list(self.db.scalars(statement).all())

    def get_by_statut(self, statut: str) -> list[Colis]:
        statement = select(Colis).where(Colis.statut == statut)
        return list(self.db.scalars(statement).all())

    def create(self, colis_data: dict) -> Colis:
        colis = Colis(**colis_data)
        self.db.add(colis)
        self.db.flush()
        return colis

    def update(self, colis: Colis, colis_data: dict) -> Colis:
        for key, value in colis_data.items():
            setattr(colis, key, value)
        self.db.flush()
        return colis

    def delete(self, colis: Colis) -> None:
        self.db.delete(colis)
        self.db.flush()
