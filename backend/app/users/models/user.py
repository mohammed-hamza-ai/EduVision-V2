from datetime import datetime
from uuid import UUID
from uuid import uuid4

from pydantic import BaseModel
from pydantic import Field


class User(
    BaseModel,
):
    """
    Represents an EduVision
    user.
    """

    user_id: UUID = Field(
        default_factory=uuid4,
    )

    name: str

    email: str

    created_at: datetime = Field(
        default_factory=datetime.utcnow,
    )