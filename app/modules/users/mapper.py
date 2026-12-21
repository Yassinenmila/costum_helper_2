from .models import User
from .schemas import UserResponse


def user_to_schema(user: User) -> UserResponse:
    return UserResponse.model_validate(user)


def users_to_schema(users: list[User]) -> list[UserResponse]:
    return [user_to_schema(user) for user in users]