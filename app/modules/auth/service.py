
from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.modules.users.models import User
from app.core.security import (
    verify_password,
    create_access_token
)


class AuthService:

    def __init__(self, db: AsyncSession):
        self.db = db

    async def login(self, email: str, password: str):

        result = await self.db.execute(
            select(User).where(User.email == email)
        )

        user = result.scalar_one_or_none()

        if user is None or not verify_password(
            password,
            user.password
        ):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Email ou mot de passe incorrect"
            )

        token = create_access_token(
            user_id=user.id,
            role=user.role
        )

        return {
            "access_token": token,
            "token_type": "bearer"
        }
