from datetime import datetime

from pydantic import BaseModel, ConfigDict


class ColisCreate(BaseModel):
    description: str | None = None
    poids: float | None = None
    priorite: str = "NORMALE"
    ville_destination: str | None = None

    client_id: int
    destinataire_id: int
    zone_id: int


class ColisUpdate(BaseModel):
    description: str | None = None
    poids: float | None = None
    priorite: str | None = None
    ville_destination: str | None = None
    livreur_id: int | None = None
    zone_id: int | None = None


class ColisResponse(BaseModel):
    id: int
    description: str | None
    poids: float | None
    statut: str
    priorite: str
    ville_destination: str | None
    date_creation: datetime
    client_id: int
    destinataire_id: int
    livreur_id: int | None
    zone_id: int

    model_config = ConfigDict(from_attributes=True)