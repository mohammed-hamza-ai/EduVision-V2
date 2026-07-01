from datetime import UTC, datetime
from uuid import UUID, uuid4

from pydantic import BaseModel, Field

from app.knowledge.models.image import Image
from app.knowledge.models.metadata import DocumentMetadata
from app.knowledge.models.image import Image
from app.knowledge.models.metadata import DocumentMetadata

class Document(BaseModel):
    """
    Represents a parsed document.

    This is the canonical internal representation of an uploaded
    document before it is converted into KnowledgeRecords.
    """

    document_id: UUID

    filename: str

    file_type: str

    metadata: DocumentMetadata

    pages: list[str] = Field(
        default_factory=list,
    )

    images: list[Image] = Field(
        default_factory=list,
    )

    created_at: datetime = Field(
        default_factory=lambda: datetime.now(UTC),
    )