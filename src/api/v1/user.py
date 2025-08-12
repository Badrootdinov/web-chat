from fastapi import APIRouter, Depends, status

from schemas.user import CreateUserSchema, LoginUserSchema, GetUserSchema
from services.user import UserService
from schemas.auth import TokenResponseSchema

router = APIRouter(prefix="/users", tags=["Users"])


@router.post("/register", status_code=status.HTTP_201_CREATED, response_model=GetUserSchema)
async def register_user(
    user: CreateUserSchema,
    user_service: UserService = Depends(),
) -> GetUserSchema:
    return await user_service.register_user(user=user)


@router.post("/login",  status_code=status.HTTP_200_OK, response_model=TokenResponseSchema)
async def login_user(
    credentials: LoginUserSchema,
    user_service: UserService = Depends(),
) -> TokenResponseSchema:
    return await user_service.login_user(credentials=credentials)

