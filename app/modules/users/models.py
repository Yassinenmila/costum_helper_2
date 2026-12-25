from sqlalchemy import String, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base

class User(Base):

    __tablename__ = "users"

    id:Mapped [int]= mapped_column(
        Integer,
        primary_key=True,
        index= True
    )

    email: Mapped[str]=mapped_column(
        String(255),
        unique=True,
        nullable=False
    )

    password: Mapped[str]= mapped_column(
        String(255),
        nullable=False
    )

    role: Mapped[str] = mapped_column(
        String(30),
        nullable=False
    )


    livreur : Mapped["Livreur | None"] = relationship(
        "Livreur",
        back_populates="user",
        uselist=False
    )

    client: Mapped["Client | None"] = relationship(
        "Client",
        back_populates="user",
        uselist=False
    )