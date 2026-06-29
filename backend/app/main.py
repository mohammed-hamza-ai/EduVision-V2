from fastapi import FastAPI
from api.conversation import router as conversation_router
from api.chat import router as chat_router
from core.exceptions import (
    EduVisionError,
    eduvision_error_handler,
)
app = FastAPI(
    title="EduVision V2"
)

app.add_exception_handler(
    EduVisionError,
    eduvision_error_handler,
)

app.include_router(chat_router)
app.include_router(conversation_router)