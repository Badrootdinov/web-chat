import uvicorn
from fastapi import FastAPI

from api.router import api_router
from core.config import settings

from core.middlewares import middleware

app = FastAPI(
    title=settings().PROJECT_NAME,
    openapi_url="/api/openapi.json",
    docs_url="/api/swagger",
    middleware=middleware,
)

app.include_router(api_router)

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
