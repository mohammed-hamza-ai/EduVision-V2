from fastapi import FastAPI

from api.chat import router as chat_router

app = FastAPI(
    title="EduVision V2"
)

app.include_router(chat_router)