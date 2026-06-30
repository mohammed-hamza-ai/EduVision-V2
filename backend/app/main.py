from fastapi import FastAPI
from app.conversation.api.conversation import router as conversation_router
from app.conversation.api.chat import router as chat_router
from app.core.exceptions import (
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