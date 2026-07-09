from uuid import UUID

from pydantic import BaseModel


class ImageRequest(BaseModel):
    """
    Request for retrieving
    relevant PDF images.
    """

    conversation_id: UUID
    
    message_id: UUID

    query: str