from fastapi import APIRouter, WebSocket, Depends
from core.dependencies import get_current_user_ws
from schemas.user import GetUserSchema
from schemas.message import CreateMessageSchema
from services.message import MessageService
from services.websocket import ws_manager
from core.dependencies import get_message_service
router = APIRouter()


@router.websocket("/chat")
async def websocket_chat(
    websocket: WebSocket,
    user: GetUserSchema = Depends(get_current_user_ws),
    service: MessageService = Depends(get_message_service),
):
    await ws_manager.connect(websocket)

    try:
        while True:
            data = await websocket.receive_json()
            message_data = CreateMessageSchema(**data)
            message = await service.create_message(user_id=user.id, message_data=message_data)
            msg_dict = message.model_dump()
            msg_dict["created_at"] = msg_dict["created_at"].isoformat()
            await ws_manager.broadcast(msg_dict)
    except Exception as e:
        ws_manager.disconnect(websocket)
        print(f"WebSocket error: {e}")