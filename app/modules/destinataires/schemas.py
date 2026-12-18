from pydantic import BaseModel, ConfigDict, EmailStr


class DestinataireCreate(BaseModel):
    nom: str
    prenom: str
    telephone: str | None = None
    adresse: str | None = None
    email: EmailStr | None = None


class DestinataireUpdate(BaseModel):
    nom: str | None = None
    prenom: str | None = None
    telephone: str | None = None
    adresse: str | None = None
    email: EmailStr | None = None


class DestinataireResponse(BaseModel):
    id: int
    nom: str
    prenom: str
    telephone: str | None
    adresse: str | None
    email: EmailStr | None

    model_config = ConfigDict(from_attributes=True)