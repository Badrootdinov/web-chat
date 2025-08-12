from fastapi import APIRouter, Depends, status
from schemas.message import CreateMessageSchema
from services.message import MessageService
from core.dependencies import get_message_service
from schemas.message import GetMessageSchema
from schemas.user import GetUserSchema
from core.dependencies import get_current_user_ws

router = APIRouter()


@router.post("/", status_code=status.HTTP_201_CREATED, response_model=GetMessageSchema)
async def create_message(
    message: CreateMessageSchema,
    user: GetUserSchema = Depends(get_current_user_ws),
    message_service: MessageService = Depends(get_message_service),
) -> GetMessageSchema:
    return await message_service.create_message(user_id=user.id, message_data=message)


@router.get("/history", status_code=status.HTTP_200_OK, response_model=list[GetMessageSchema])
async def get_message_history(
    limit: int = 50,
    message_service: MessageService = Depends(get_message_service),
) -> list[GetMessageSchema]:
    return await message_service.get_last_messages(limit=limit)

