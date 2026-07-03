from datetime import UTC, datetime
from uuid import UUID, uuid4

from pydantic import BaseModel, Field

from app.knowledge.models.image import Image
from app.knowledge.models.metadata import DocumentMetadata


class KnowledgeRecord(BaseModel):
    """
    Represents a unit of knowledge extracted from a document.

    This model is progressively enriched throughout
    the RAG pipeline.
    """

    record_id: UUID = Field(
        default_factory=uuid4,
    )

    document_id: UUID

    filename: str

    source_type: str

    source_number: int

    raw_text: str

    clean_text: str | None = None

    images: list[Image] = Field(
        default_factory=list,
    )

    metadata: DocumentMetadata

    created_at: datetime = Field(
        default_factory=lambda: datetime.now(UTC),
    )
    
    chunk_index: int | None = None

    parent_record_id: UUID | None = None
    
    summary: str | None = None

    keywords: list[str] = Field(
        default_factory=list,
    )
    
    embedding: list[float] | None = None

