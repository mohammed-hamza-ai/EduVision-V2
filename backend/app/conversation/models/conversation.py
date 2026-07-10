from datetime import datetime, UTC
from uuid import UUID, uuid4

from pydantic import BaseModel, Field

from app.conversation.models.branch import Branch
from app.conversation.models.message import Message


class Conversation(BaseModel):
    """
    Represents a conversation containing one or more execution branches.
    """

    user_id: UUID

    conversation_id: UUID = Field(default_factory=uuid4)

    title: str = "Untitled Conversation"

    active_branch_id: UUID | None = None
    
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(UTC)
    )

    updated_at: datetime = Field(
        default_factory=lambda: datetime.now(UTC)
    )

    branches: dict[UUID, Branch] = Field(
        default_factory=dict
    )

    message_graph: dict[UUID, Message] = Field(
        default_factory=dict
    )
    
    document_ids: list[UUID] = Field(
        default_factory=list,
    )