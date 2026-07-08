from pydantic import BaseModel


class WebImage(BaseModel):
    """
    Represents a web image
    returned from an internet
    image search.
    """

    title: str

    image_url: str

    source_url: str