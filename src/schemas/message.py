from datetime import datetime
from schemas.base import BaseSchema
from schemas.mixins import IDSchema


class CreateMessageSchema(BaseSchema):
    content: str


class GetMessageSchema(IDSchema):
    user_id: int
    username: str
    content: str
    created_at: datetime
