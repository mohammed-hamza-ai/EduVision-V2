from uuid import UUID

from pydantic import BaseModel


class RetrievalResult(BaseModel):
    """
    Represents a knowledge record
    retrieved from the knowledge
    retrieval system.
    """

    record_id: UUID

    document_id: UUID

    filename: str

    source_type: str

    source_number: int

    chunk_index: int

    clean_text: str

    summary: str

    keywords: list[str]

    distance: float