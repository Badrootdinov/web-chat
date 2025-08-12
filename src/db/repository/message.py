from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import insert, select
from db.models.message import Message
from sqlalchemy.orm import joinedload

from schemas.message import GetMessageSchema


class MessageRepository:
    def __init__(self, session: AsyncSession):
        self._session = session

    async def create(self, user_id: int, content: str) -> GetMessageSchema:
        query = insert(Message).values(user_id=user_id, content=content).returning(Message)

        result = await self._session.execute(query)
        await self._session.commit()
        message = result.scalar_one()

        stmt_select = select(Message).options(joinedload(Message.user)).where(Message.id == message.id)
        result2 = await self._session.execute(stmt_select)
        message_with_user = result2.scalar_one()

        return message_with_user

    async def get_last_messages(self, limit: int = 50) -> list[GetMessageSchema]:
        query = select(Message).options(joinedload(Message.user)).order_by(Message.created_at.desc()).limit(limit)

        result = await self._session.execute(query)
        messages = result.scalars().all()
        return list(reversed(messages))


