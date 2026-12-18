from datetime import datetime

from pydantic import BaseModel, ConfigDict


class HistoriqueCreate(BaseModel):
    colis_id: int
    statut: str
    commentaire: str | None = None


class HistoriqueResponse(BaseModel):
    id: int
    colis_id: int
    statut: str
    date_changement: datetime
    commentaire: str | None

    model_config = ConfigDict(from_attributes=True)