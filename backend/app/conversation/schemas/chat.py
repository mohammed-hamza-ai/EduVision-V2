from pydantic import BaseModel, Field
from uuid import UUID
from app.knowledge.models.retrieval_context import RetrievalContext
from app.knowledge.models.retrieved_image import (
    RetrievedImage,
)


class ChatRequest(BaseModel):
    conversation_id: UUID
    message: str


class ChatResponse(BaseModel):
    """
    Response returned by the
    AI assistant.
    """

    response: str

    model: str

    message_id: UUID

    