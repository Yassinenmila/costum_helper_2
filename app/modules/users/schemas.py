from pydantic import BaseModel, ConfigDict, EmailStr
from typing import Optional


# Création d'un utilisateur
class UserCreate(BaseModel):
    email: EmailStr
    password: str
    role: str = "CLIENT"


# Connexion
class UserLogin(BaseModel):
    email: EmailStr
    password: str


# Modification d'un utilisateur
class UserUpdate(BaseModel):
    email: Optional[EmailStr] = None
    password: Optional[str] = None


# Réponse API
class UserResponse(BaseModel):
    id: int
    email: EmailStr

    model_config = ConfigDict(from_attributes=True)
