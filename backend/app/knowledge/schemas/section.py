from pydantic import BaseModel, Field

from app.knowledge.models.image import Image


class Section(BaseModel):
    """
    Represents a logical section extracted from a document.

    This is an intermediate object used while converting
    a Document into KnowledgeRecords.
    """

    source_type: str

    source_number: int

    title: str | None = None

    text: str

    images: list[Image] = Field(
        default_factory=list,
    )
    
    chunk_index: int | None = None