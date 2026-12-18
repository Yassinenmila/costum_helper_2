from pydantic import BaseModel, ConfigDict


class ClientCreate(BaseModel):
    user_id: int
    nom: str
    prenom: str
    telephone: str | None = None
    adresse: str | None = None


class ClientUpdate(BaseModel):
    nom: str | None = None
    prenom: str | None = None
    telephone: str | None = None
    adresse: str | None = None


class ClientResponse(BaseModel):
    id: int
    user_id: int
    nom: str
    prenom: str
    telephone: str | None
    adresse: str | None

    model_config = ConfigDict(from_attributes=True)