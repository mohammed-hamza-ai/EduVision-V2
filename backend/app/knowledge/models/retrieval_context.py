from pydantic import BaseModel
from app.knowledge.models.retrieval_result import RetrievalResult

class RetrievalContext(BaseModel):
    retrieved_chunks: list[RetrievalResult]