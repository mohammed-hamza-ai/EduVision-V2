from uuid import UUID
from pydantic import BaseModel
from datetime import datetime

class ConversationRequest(BaseModel):
    """
    Request body for conversation operations.
    """

    title: str | None = None


class ConversationResponse(BaseModel):
    """
    Response containing conversation details.
    """

    conversation_id: UUID
    active_branch_id: UUID
    title: str
    created_at: datetime
    updated_at: datetime


class ForkBranchRequest(BaseModel):
    """
    Request body for creating a new branch.
    """

    parent_branch_id: UUID

    fork_message_id: UUID

    name: str | None = None
    

class ForkBranchResponse(BaseModel):
    branch_id: UUID
    parent_branch_id: UUID | None
    name: str
    

class SwitchBranchRequest(BaseModel):
    """
    Request body for switching the active branch.
    """

    branch_id: UUID


class SwitchBranchResponse(BaseModel):
    """
    Response returned after switching branches.
    """

    active_branch_id: UUID
    name: str


