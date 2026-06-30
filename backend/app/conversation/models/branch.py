from datetime import datetime, UTC
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


class Branch(BaseModel):
    """
    Represents an independent execution context within a conversation.
    """

    branch_id: UUID = Field(default_factory=uuid4)

    conversation_id: UUID

    parent_branch_id: UUID | None = None

    fork_message_id: UUID | None = None

    head_message_id: UUID | None = None

    name: str 

    created_at: datetime = Field(
        default_factory=lambda: datetime.now(UTC)
    )

    updated_at: datetime = Field(
        default_factory=lambda: datetime.now(UTC)
    )