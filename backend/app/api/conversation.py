from fastapi import APIRouter
from uuid import UUID

from core.logger import logger
from schemas.conversation import (
    ConversationRequest,
    ConversationResponse,
    ForkBranchRequest,
    ForkBranchResponse,
    SwitchBranchRequest,
    SwitchBranchResponse,
)
from services.dependencies import conversation_service

router = APIRouter()

@router.post(
    "/conversation",
    response_model=ConversationResponse,
)
def create_conversation(
    request: ConversationRequest,
):
    """
    Creates a new conversation with a main branch.
    """

    logger.info(
        "POST /conversation request received."
    )

    conversation = conversation_service.create_conversation(
        title=request.title,
    )

    logger.info(
        "Conversation successfully created."
    )

    return ConversationResponse(
        conversation_id=conversation.conversation_id,
        active_branch_id=conversation.active_branch_id,
        title=conversation.title,
        created_at=conversation.created_at,
        updated_at=conversation.updated_at,
    )
    
    
@router.get(
    "/conversation/{conversation_id}",
    response_model=ConversationResponse,
)
def get_conversation(
    conversation_id: UUID,
):
    """
    Returns a conversation by its ID.
    """

    logger.info(
        f"GET /conversation/{conversation_id} request received."
    )

    conversation = conversation_service.get_conversation(
        conversation_id
    )

    logger.info(
        "Conversation successfully retrieved."
    )

    return ConversationResponse(
        conversation_id=conversation.conversation_id,
        title=conversation.title,
        active_branch_id=conversation.active_branch_id,
        created_at=conversation.created_at,
        updated_at=conversation.updated_at,
    )
    
@router.delete("/conversation/{conversation_id}")
def delete_conversation(
    conversation_id: UUID,
):
    """
    Deletes a conversation.
    """

    logger.info(
        f"DELETE /conversation/{conversation_id} request received."
    )

    conversation_service.delete_conversation(
        conversation_id
    )

    logger.info(
        "Conversation successfully deleted."
    )

    return {
        "message": "Conversation deleted successfully."
    }
    

@router.post(
    "/conversation/{conversation_id}/fork",
    response_model=ForkBranchResponse,
)
def fork_branch(
    conversation_id: UUID,
    request: ForkBranchRequest,
):
    """
    Creates a new branch from an existing branch.
    """

    logger.info(
        f"POST /conversation/{conversation_id}/fork request received."
    )

    branch = conversation_service.fork_branch(
        conversation_id=conversation_id,
        parent_branch_id=request.parent_branch_id,
        fork_message_id=request.fork_message_id,
        name=request.name,
    )

    logger.info(
        "Branch successfully created."
    )

    return ForkBranchResponse(
        branch_id=branch.branch_id,
        parent_branch_id=branch.parent_branch_id,
        name=branch.name,
    )
    
    
@router.post(
    "/conversation/{conversation_id}/switch",
    response_model=SwitchBranchResponse,
)
def switch_branch(
    conversation_id: UUID,
    request: SwitchBranchRequest,
):
    """
    Switches the active branch of a conversation.
    """

    logger.info(
        f"POST /conversation/{conversation_id}/switch request received."
    )

    branch = conversation_service.switch_branch(
        conversation_id=conversation_id,
        branch_id=request.branch_id,
    )

    logger.info(
        "Branch successfully switched."
    )

    return SwitchBranchResponse(
        active_branch_id=branch.branch_id,
        name=branch.name,
    )