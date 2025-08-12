from db.repository.message import MessageRepository
from schemas.message import CreateMessageSchema, GetMessageSchema


class MessageService:
    def __init__(self, message_repository: MessageRepository):
        self._message_repository = message_repository

    async def create_message(self, user_id: int, message_data: CreateMessageSchema) -> GetMessageSchema:
        message = await self._message_repository.create(
            user_id=user_id,
            content=message_data.content
        )

        return GetMessageSchema.model_validate(message)

    async def get_last_messages(self, limit: int = 50) -> list[GetMessageSchema]:
        message = await self._message_repository.get_last_messages(limit=limit)

        return GetMessageSchema.model_validate(message)

