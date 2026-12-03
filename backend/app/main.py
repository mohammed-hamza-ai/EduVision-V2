from fastapi import FastAPI
from app.conversation.api.conversation import router as conversation_router
from app.conversation.api.chat import router as chat_router
from app.core.exceptions import (
    EduVisionError,
    eduvision_error_handler,
)
from app.knowledge.api.ingestion import (
    router as knowledge_router,
)
from fastapi.staticfiles import StaticFiles
from app.auth.api.auth import (
    router as auth_router,
)
from fastapi.middleware.cors import (
    CORSMiddleware,
)
import os

app = FastAPI(
    title="EduVision V2"
)

app.add_exception_handler(
    EduVisionError,
    eduvision_error_handler,
)

app.include_router(chat_router)
app.include_router(conversation_router)
app.include_router(knowledge_router)
app.include_router(
    auth_router,
)

app.mount(
    "/images",
    StaticFiles(directory="data/images"),
    name="images",
)

allowed_origins = [
    origin.strip()
    for origin in os.getenv("FRONTEND_ORIGINS", "").split(",")
    if origin.strip()
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
