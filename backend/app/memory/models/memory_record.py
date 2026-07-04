from datetime import UTC, datetime
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


class MemoryRecord(BaseModel):
    """
    Represents a memory extracted
    from a conversation.

    This model is progressively
    enriched throughout the
    memory pipeline.
    """

    memory_id: UUID = Field(
        default_factory=uuid4,
    )

    conversation_id: UUID

    branch_id: UUID

    user_message_id: UUID

    assistant_message_id: UUID

    interaction_index: int

    raw_memory: str

    clean_memory: str | None = None

    summary: str | None = None

    keywords: list[str] = Field(
        default_factory=list,
    )

    embedding: list[float] = Field(
        default_factory=list,
    )

    created_at: datetime = Field(
        default_factory=lambda: datetime.now(
            UTC,
        ),
    )