from sqlalchemy import insert, select

from db.models.user import User
from db.repository.base import BaseDatabaseRepository
from schemas.mixins import IDSchema
from schemas.user import GetUserSchema
from schemas.auth import InternalUserSchema


class UserRepository(BaseDatabaseRepository):
    async def get_by_username(self, username: str) -> InternalUserSchema | None:
        query = select(User).where(User.username == username)

        result = await self._session.execute(query)
        user = result.scalars().first()

        if user is None:
            return None

        return InternalUserSchema.model_validate(user)

    async def create_user(self, username: str, hashed_password: str) -> IDSchema:
        query = insert(User).values(username=username, hashed_password=hashed_password).returning(User.id)

        result = await self._session.execute(query)
        user_id = result.scalar_one()
        return IDSchema(id=user_id)

    async def get_by_id(self, user_id: int) -> GetUserSchema | None:
        query = select(User).where(User.id == user_id)

        result = await self._session.execute(query)
        return result.scalars().first()

    # from sqlalchemy import select
    # from db.models import User
    # from sqlalchemy.ext.asyncio import AsyncSession
    #
    # class UserRepository:
    #     def __init__(self, session: AsyncSession):
    #         self.session = session
    #
    #     async def get_by_username(self, username: str) -> User | None:
    #         result = await self.session.execute(select(User).where(User.username == username))
    #         return result.scalars().first()
    #
    #     async def create(self, username: str, password_hash: str) -> User:
    #         user = User(username=username, password_hash=password_hash)
    #         self.session.add(user)
    #         await self.session.flush()
    #         return user
    #
    #     async def get_by_id(self, id: int) -> User | None:
    #         result = await self.session.get(User, id)
    #         return result