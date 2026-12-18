
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.historique.models import Historique


class HistoriqueRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(
        self,
        historique_id: int
    ) -> Historique | None:
        return self.db.get(Historique, historique_id)

    def get_by_colis_id(
        self,
        colis_id: int
    ) -> list[Historique]:
        statement = (
            select(Historique)
            .where(Historique.colis_id == colis_id)
            .order_by(Historique.date_changement.desc())
        )
        return list(self.db.scalars(statement).all())

    def create(self, historique_data: dict) -> Historique:
        historique = Historique(**historique_data)
        self.db.add(historique)
        self.db.flush()
        return historique
