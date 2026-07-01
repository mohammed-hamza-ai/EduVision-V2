from pydantic import BaseModel, Field


class DocumentMetadata(BaseModel):
    """
    Metadata extracted from a document.
    """

    title: str | None = None

    author: str | None = None

    subject: str | None = None

    keywords: list[str] = Field(
        default_factory=list,
    )

    language: str | None = None

    page_count: int

    file_size: int | None = None