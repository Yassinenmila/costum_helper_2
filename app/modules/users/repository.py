
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.users.models import User


class UserRepository:

    def __init__(self, db: Session):
        self.db = db

    # Récupérer un utilisateur par son ID
    def get_by_id(self, user_id: int) -> User | None:
        statement = select(User).where(User.id == user_id)
        return self.db.scalar(statement)

    # Récupérer un utilisateur par son email
    def get_by_email(self, email: str) -> User | None:
        statement = select(User).where(User.email == email)
        return self.db.scalar(statement)

    # Récupérer tous les utilisateurs
    def get_all(self) -> list[User]:
        statement = select(User)
        return list(self.db.scalars(statement).all())

    # Créer un utilisateur
    def create(self, user_data: dict) -> User:
        user = User(**user_data)

        self.db.add(user)
        self.db.flush()

        return user

    # Modifier un utilisateur
    def update(self, user: User, user_data: dict) -> User:
        for key, value in user_data.items():
            setattr(user, key, value)

        self.db.flush()

        return user

    # Supprimer un utilisateur
    def delete(self, user: User) -> None:
        self.db.delete(user)
        self.db.flush()
