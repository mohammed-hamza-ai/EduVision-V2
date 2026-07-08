from uuid import UUID

from pydantic import BaseModel


class RetrievedImage(BaseModel):
    """
    Represents an image retrieved
    for a user query.
    """

    document_id: UUID

    filename: str

    page_number: int

    image_index: int

    image_url: str