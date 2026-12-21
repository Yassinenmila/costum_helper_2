
from sqlalchemy.ext.asyncio import AsyncSession

from .repository import UserRepository
from .mapper import user_to_schema, users_to_schema


class UserService:

    def __init__(self, db: AsyncSession, password_hasher):
        self.repository = UserRepository(db)
        self.password_hasher = password_hasher

    async def create_user(self, data):
        user_data = data.model_dump()

        existing_user = await self.repository.get_by_email(
            user_data["email"]
        )

        if existing_user:
            raise ValueError("Cet email est déjà utilisé")

        user_data["password"] = self.password_hasher(
            user_data["password"]
        )

        user = await self.repository.create(user_data)

        return user_to_schema(user)

    async def get_user(self, user_id: int):
        user = await self.repository.get_by_id(user_id)

        if not user:
            raise ValueError("Utilisateur introuvable")

        return user_to_schema(user)

    async def get_all_users(self):
        users = await self.repository.get_all()

        return users_to_schema(users)

    async def update_user(self, user_id: int, data):
        user_data = data.model_dump(exclude_unset=True)

        user = await self.repository.get_by_id(user_id)

        if not user:
            raise ValueError("Utilisateur introuvable")

        if "email" in user_data:
            existing_user = await self.repository.get_by_email(
                user_data["email"]
            )

            if existing_user and existing_user.id != user_id:
                raise ValueError("Cet email est déjà utilisé")

        if user_data.get("password"):
            user_data["password"] = self.password_hasher(
                user_data["password"]
            )

        updated_user = await self.repository.update(
            user_id,
            user_data
        )

        return user_to_schema(updated_user)

    async def delete_user(self, user_id: int):
        deleted = await self.repository.delete(user_id)

        if not deleted:
            raise ValueError("Utilisateur introuvable")

        return True
v