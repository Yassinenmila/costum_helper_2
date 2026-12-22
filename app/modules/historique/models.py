
from datetime import datetime

from sqlalchemy import ForeignKey, String, Text, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Historique(Base):
    __tablename__ = "historiques"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)

    colis_id: Mapped[int] = mapped_column(
        ForeignKey("colis.id"),
        nullable=False
    )

    statut: Mapped[str] = mapped_column(
        String(30),
        nullable=False
    )

    date_changement: Mapped[datetime] = mapped_column(
        DateTime,
        server_default=func.now()
    )

    commentaire: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    # Relation
    colis: Mapped["Colis"] = relationship(
        "Colis",
        back_populates="historiques"
    )
