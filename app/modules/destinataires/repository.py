
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.destinataires.models import Destinataire


class DestinataireRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, destinataire_id: int) -> Destinataire | None:
        return self.db.get(Destinataire, destinataire_id)

    def get_all(self) -> list[Destinataire]:
        statement = select(Destinataire)
        return list(self.db.scalars(statement).all())

    def create(self, destinataire_data: dict) -> Destinataire:
        destinataire = Destinataire(**destinataire_data)
        self.db.add(destinataire)
        self.db.flush()
        return destinataire

    def update(
        self,
        destinataire: Destinataire,
        destinataire_data: dict
    ) -> Destinataire:
        for key, value in destinataire_data.items():
            setattr(destinataire, key, value)
        self.db.flush()
        return destinataire

    def delete(self, destinataire: Destinataire) -> None:
        self.db.delete(destinataire)
        self.db.flush()
