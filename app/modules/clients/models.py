from sqlalchemy import String, Integer, ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Client(Base):
    __tablename__ = "clients"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        unique=True,
        nullable=False
    )

    nom: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    prenom: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    telephone: Mapped[str | None] = mapped_column(
        String(20)
    )

    adresse: Mapped[str | None] = mapped_column(
        Text
    )

    user: Mapped["User"] = relationship(
        "User",
        back_populates="client"
    )

    colis: Mapped[list["Colis"]] = relationship(
        "Colis",
        back_populates="client"
    )