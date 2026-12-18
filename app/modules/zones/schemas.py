from pydantic import BaseModel, ConfigDict


class ZoneCreate(BaseModel):
    nom: str
    code_postal: str | None = None


class ZoneUpdate(BaseModel):
    nom: str | None = None
    code_postal: str | None = None


class ZoneResponse(BaseModel):
    id: int
    nom: str
    code_postal: str | None

    model_config = ConfigDict(from_attributes=True)