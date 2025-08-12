from fastapi import APIRouter

from api.v1.user import router as users_router
from api.v1.message import router as messages_router
from api.v1.websocket import router as websocket_router
from core.config import settings

v1_router = APIRouter(prefix="/v1")
v1_router.include_router(users_router)
v1_router.include_router(messages_router, prefix="/messages")
v1_router.include_router(websocket_router)

project_router = APIRouter(prefix=f"/{settings().PROJECT_NAME}")
project_router.include_router(v1_router)

api_router = APIRouter(prefix="/api")
api_router.include_router(project_router)
