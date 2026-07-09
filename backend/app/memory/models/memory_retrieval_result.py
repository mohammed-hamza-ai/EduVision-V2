from uuid import UUID

from pydantic import BaseModel


class MemoryRetrievalResult(BaseModel):
    """
    Represents a memory retrieved
    from the long-term memory
    system.
    """
    
    memory_id: UUID

    conversation_id: UUID

    branch_id: UUID

    interaction_index: int

    raw_memory: str

    summary: str

    distance: float