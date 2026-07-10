from datetime import (
    UTC,
    datetime,
)
from uuid import (
    UUID,
)

from pydantic import (
    BaseModel,
    Field,
)

from app.knowledge.models.image import (
    Image,
)
from app.knowledge.models.metadata import (
    DocumentMetadata,
)
from app.knowledge.models.processing_status import (
    ProcessingStatus,
)


class Document(BaseModel):
    """
    Represents a parsed document.

    This is the canonical internal
    representation of an uploaded
    document before it is converted
    into KnowledgeRecords.
    """
    user_id: UUID
    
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
        default_factory=lambda: (
            datetime.now(
                UTC,
            )
        ),
    )

    status: ProcessingStatus = (
        ProcessingStatus.UPLOADED
    )

    knowledge_record_count: int = 0
    
    file_path: str = ""