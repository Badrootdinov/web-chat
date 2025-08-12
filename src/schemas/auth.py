from schemas.base import BaseSchema


class TokenResponseSchema(BaseSchema):
    access_token: str
    token_type: str = "bearer"


class InternalUserSchema(BaseSchema):
    id: int
    username: str
    hashed_password: str
