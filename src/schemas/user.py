from pydantic import Field, ConfigDict
from schemas.base import BaseSchema
from schemas.mixins import IDSchema


class CreateUserSchema(BaseSchema):
    username: str = Field(..., min_length=3, max_length=50)
    password: str = Field(..., min_length=6)


class LoginUserSchema(BaseSchema):
    username: str
    password: str


class GetUserSchema(IDSchema):
    id: int
    username: str
    model_config = ConfigDict(from_attributes=True)


