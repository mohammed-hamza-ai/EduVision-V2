from datetime import UTC, datetime
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


class Image(BaseModel):
    """
    Represents an image extracted from a document.
    """

    image_id: UUID = Field(
        default_factory=uuid4,
    )

    document_id: UUID

    page_number: int

    image_index: int

    file_path: str

    created_at: datetime = Field(
        default_factory=lambda: datetime.now(UTC),
    )
    
    chunk_index: int | None = None