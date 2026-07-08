from pydantic import BaseModel
from app.knowledge.models.web_image import WebImage

class WebImageResponse(BaseModel):
    images: list[WebImage]