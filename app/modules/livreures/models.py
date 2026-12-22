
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
        String(100),
        nullable=True
    )

    zone_id: Mapped[int | None] = mapped_column(
        ForeignKey("zones.id"),
        nullable=True
    )

    # Relations
    user: Mapped["User"] = relationship(
        "User",
        back_populates="livreur"
    )

    zone: Mapped["Zone | None"] = relationship(
        "Zone",
        back_populates="livreurs"
    )

    colis: Mapped[list["Colis"]] = relationship(
        "Colis",
        back_populates="livreur"
    )

