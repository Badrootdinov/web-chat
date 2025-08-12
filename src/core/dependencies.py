from fastapi import WebSocket

from db.repository.user import UserRepository
from services.user import UserService

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer

from services.message import MessageService
from fastapi import Depends
from db.session import get_base_session
from sqlalchemy.ext.asyncio import AsyncSession
from db.repository.message import MessageRepository
from fastapi import WebSocket, status
from fastapi.exceptions import HTTPException
from core.security import decode_access_token
from schemas.user import GetUserSchema

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/webchat/v1/users/login")


async def get_current_user_ws(websocket: WebSocket, session: AsyncSession = Depends(get_base_session)) -> GetUserSchema:
    token = websocket.query_params.get("token")
    if not token:
        await websocket.close(code=status.WS_1008_POLICY_VIOLATION)
        raise HTTPException(status_code=400, detail="Missing token")

    try:
        payload = decode_access_token(token)
        user_id = int(payload.get("sub"))
    except Exception:
        await websocket.close(code=status.WS_1008_POLICY_VIOLATION)
        raise HTTPException(status_code=403, detail="Invalid token")

    user_service = UserService(UserRepository(session))
    user = await user_service.get_user_by_id(user_id)
    if not user:
        await websocket.close(code=status.WS_1008_POLICY_VIOLATION)
        raise HTTPException(status_code=404, detail="User not found")

    return GetUserSchema.model_validate(user)


def get_message_repository(session: AsyncSession = Depends(get_base_session)) -> MessageRepository:
    return MessageRepository(session=session)


def get_message_service(session: AsyncSession = Depends(get_base_session)) -> MessageService:
    return MessageService(message_repository=MessageRepository(session=session))