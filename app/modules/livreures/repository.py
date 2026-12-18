
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.livreures.models import Livreur


class LivreurRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, livreur_id: int) -> Livreur | None:
        return self.db.get(Livreur, livreur_id)

    def get_by_user_id(self, user_id: int) -> Livreur | None:
        statement = select(Livreur).where(Livreur.user_id == user_id)
        return self.db.scalar(statement)

    def get_by_zone_id(self, zone_id: int) -> list[Livreur]:
        statement = select(Livreur).where(Livreur.zone_id == zone_id)
        return list(self.db.scalars(statement).all())

    def get_all(self) -> list[Livreur]:
        statement = select(Livreur)
        return list(self.db.scalars(statement).all())

    def create(self, livreur_data: dict) -> Livreur:
        livreur = Livreur(**livreur_data)
        self.db.add(livreur)
        self.db.flush()
        return livreur

    def update(self, livreur: Livreur, livreur_data: dict) -> Livreur:
        for key, value in livreur_data.items():
            setattr(livreur, key, value)
        self.db.flush()
        return livreur

    def delete(self, livreur: Livreur) -> None:
        self.db.delete(livreur)
        self.db.flush()
