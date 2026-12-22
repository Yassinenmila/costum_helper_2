
from datetime import datetime

from sqlalchemy import (
    ForeignKey,
    String,
    Text,
    Float,
    DateTime,
    func
)

from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Colis(Base):
    __tablename__ = "colis"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)

    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    poids: Mapped[float | None] = mapped_column(
        Float,
        nullable=True
    )

    statut: Mapped[str] = mapped_column(
        String(30),
        nullable=False,
        server_default="CREE"
    )

    priorite: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        server_default="NORMALE"
    )

    ville_destination: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True
    )

    date_creation: Mapped[datetime] = mapped_column(
        DateTime,
        server_default=func.now()
    )

    # Clés étrangères
    client_id: Mapped[int] = mapped_column(
        ForeignKey("clients.id"),
        nullable=False
    )

    destinataire_id: Mapped[int] = mapped_column(
        ForeignKey("destinataires.id"),
        nullable=False
    )

    livreur_id: Mapped[int | None] = mapped_column(
        ForeignKey("livreurs.id"),
        nullable=True
    )

    zone_id: Mapped[int] = mapped_column(
        ForeignKey("zones.id"),
        nullable=False
    )

    # Relations
    client: Mapped["Client"] = relationship(
        "Client",
        back_populates="colis"
    )

    destinataire: Mapped["Destinataire"] = relationship(
        "Destinataire",
        back_populates="colis"
    )

    livreur: Mapped["Livreur | None"] = relationship(
        "Livreur",
        back_populates="colis"
    )

    zone: Mapped["Zone"] = relationship(
        "Zone",
        back_populates="colis"
    )

    historiques: Mapped[list["Historique"]] = relationship(
        "Historique",
        back_populates="colis"
    )
