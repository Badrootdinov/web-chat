from fastapi import Depends
from passlib.context import CryptContext

from core.exceptions import (
    user_exists_exception,
    invalid_credentials_exception,
)

from db.repository.user import UserRepository
from schemas.user import LoginUserSchema, CreateUserSchema, GetUserSchema
from services.base import BaseService
from core.security import create_access_token
from schemas.auth import TokenResponseSchema

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


class UserService(BaseService):
    def __init__(self, repository: UserRepository = Depends()) -> None:
        self.repository = repository

    def _hash_password(self, password: str) -> str:
        return pwd_context.hash(password)

    def _verify_password(self, plain_password: str, hashed_password: str) -> bool:
        return pwd_context.verify(plain_password, hashed_password)

    async def register_user(self, user: CreateUserSchema) -> GetUserSchema:
        if await self.repository.get_by_username(user.username):
            raise user_exists_exception

        hashed_password = self._hash_password(user.password)
        new_user = await self.repository.create_user(
            username=user.username,
            hashed_password=hashed_password,
        )

        return GetUserSchema.model_validate(new_user)

    async def login_user(self, credentials: LoginUserSchema) -> TokenResponseSchema:
        user = await self.repository.get_by_username(credentials.username)
        if not user or not self._verify_password(credentials.password, user.hashed_password):
            raise invalid_credentials_exception

        token = create_access_token({"sub": str(user.id)})
        return TokenResponseSchema(access_token=token, token_type="bearer")

    async def get_user_by_id(self, user_id: int) -> GetUserSchema | None:
        user = await self.repository.get_by_id(user_id)
        if user is None:
            return None
        return GetUserSchema.model_validate(user)


