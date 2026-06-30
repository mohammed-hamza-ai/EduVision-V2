from datetime import datetime, UTC
from enum import Enum
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


class MessageRole(str, Enum):
    USER = "user"
    ASSISTANT = "assistant"
    TOOL = "tool"
    SYSTEM = "system"

class Message(BaseModel):
    """
    Represents a single message within a conversation branch.
    """

    message_id: UUID = Field(default_factory=uuid4)

    parent_message_id: UUID | None = None

    branch_id: UUID

    role: MessageRole

    content: str

    timestamp: datetime = Field(
        default_factory=lambda: datetime.now(UTC)
    )