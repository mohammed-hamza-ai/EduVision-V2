from pydantic import (
    BaseModel,
)


class Animation(
    BaseModel,
):
    """
    Represents an educational
    animation retrieved from
    YouTube.
    """

    title: str

    video_id: str

    video_url: str

    thumbnail_url: str

    channel_name: str