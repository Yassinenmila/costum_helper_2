
from sqlalchemy import String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Destinataire(Base):
    __tablename__ = "destinataires"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)

    nom: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    prenom: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    telephone: Mapped[str | None] = mapped_column(
        String(20),
        nullable=True
    )

    adresse: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    email: Mapped[str | None] = mapped_column(
        String(150),
        nullable=True
    )

    # Relations
    colis: Mapped[list["Colis"]] = relationship(
        "Colis",
        back_populates="destinataire"
    )
