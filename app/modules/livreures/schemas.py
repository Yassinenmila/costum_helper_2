from pydantic import BaseModel, ConfigDict


class LivreurCreate(BaseModel):
    user_id: int
    vehicule: str | None = None
    zone_id: int | None = None


class LivreurUpdate(BaseModel):
    vehicule: str | None = None
    zone_id: int | None = None


class LivreurResponse(BaseModel):
    id: int
    user_id: int
    vehicule: str | None
    zone_id: int | None

    model_config = ConfigDict(from_attributes=True)