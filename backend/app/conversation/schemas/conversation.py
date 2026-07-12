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


class ConversationSummaryResponse(BaseModel):
    """
    Summary of a conversation.
    """

    conversation_id: UUID
    title: str | None
    active_branch_id: UUID
    created_at: datetime
    updated_at: datetime
    branch_count: int


class BranchResponse(BaseModel):
    """
    Represents a branch in a conversation.
    """

    branch_id: UUID
    parent_branch_id: UUID | None
    fork_message_id: UUID | None
    head_message_id: UUID | None
    name: str
    active: bool


class BranchListResponse(BaseModel):
    """
    List of conversation branches.
    """

    branches: list[BranchResponse]

class DocumentAssociationRequest(
    BaseModel,
):
    document_ids: list[UUID]


class MessageResponse(BaseModel):
    """
    Represents a conversation
    message.
    """

    message_id: UUID

    parent_message_id: UUID | None

    branch_id: UUID

    role: str

    content: str

    timestamp: datetime


class BranchHistoryResponse(BaseModel):
    """
    Contains the message history
    of a branch.
    """

    messages: list[MessageResponse]