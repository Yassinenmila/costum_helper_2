from sqlalchemy import String, Integer, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Livreur(Base):
    __tablename__ = "livreurs"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        unique=True,
        nullable=False
    )

    vehicule: Mapped[str | None] = mapped_column(
        String(100)
    )

    zone_id: Mapped[int | None] = mapped_column(
        ForeignKey("zones.id")
    )

    user: Mapped["User"] = relationship(
        "User",
        back_populates="livreur"
    )