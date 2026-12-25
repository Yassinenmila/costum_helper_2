
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import ConflictException, NotFoundException
from app.core.security import get_password_hash
from .repository import UserRepository
from .mapper import user_to_schema, users_to_schema


class UserService:

    def __init__(self, db: AsyncSession):
        self.repository = UserRepository(db)

    async def create_user(self, data):
        user_data = data.model_dump()

        existing_user = await self.repository.get_by_email(
            user_data["email"]
        )

        if existing_user:
            raise ConflictException("Cet email est déjà utilisé")

        user_data["password"] = get_password_hash(
            user_data["password"]
        )

        user = await self.repository.create(user_data)

        return user_to_schema(user)

    async def get_user(self, user_id: int):
        user = await self.repository.get_by_id(user_id)

        if not user:
            raise NotFoundException("Utilisateur introuvable")

        return user_to_schema(user)

    async def get_all_users(self):
        users = await self.repository.get_all()

        return users_to_schema(users)

    async def update_user(self, user_id: int, data):
        user_data = data.model_dump(exclude_unset=True)

        user = await self.repository.get_by_id(user_id)

        if not user:
            raise NotFoundException("Utilisateur introuvable")

        if "email" in user_data:
            existing_user = await self.repository.get_by_email(
                user_data["email"]
            )

            if existing_user and existing_user.id != user_id:
                raise ConflictException("Cet email est déjà utilisé")

        if user_data.get("password"):
            user_data["password"] = get_password_hash(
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
            raise NotFoundException("Utilisateur introuvable")

        return True