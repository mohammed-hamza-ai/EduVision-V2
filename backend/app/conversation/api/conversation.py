from fastapi import APIRouter
from uuid import UUID

from app.core.logger import logger
from app.conversation.schemas.conversation import (
    ConversationRequest,
    ConversationResponse,
    ForkBranchRequest,
    ForkBranchResponse,
    SwitchBranchRequest,
    SwitchBranchResponse,
    ConversationSummaryResponse,
    BranchResponse,
    BranchListResponse,
    DocumentAssociationRequest,
)
from app.conversation.services.container import conversation_service

from app.auth.dependencies.auth_dependency import (
    get_current_user,
)
from app.users.models.user import (
    User,
)
from fastapi import (
    Depends,
)
from app.conversation.schemas.conversation import (
    BranchHistoryResponse,
    MessageResponse,
)

router = APIRouter()

@router.post(
    "/conversation",
    response_model=ConversationResponse,
)


def create_conversation(
    request: ConversationRequest,
    current_user: User = Depends(get_current_user),
):
    """
    Creates a new conversation with a main branch.
    """

    logger.info(
        "POST /conversation request received."
    )

    conversation = conversation_service.create_conversation(
        current_user.user_id,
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
    current_user: User = Depends(get_current_user),
):
    """
    Returns a conversation by its ID.
    """

    logger.info(
        f"GET /conversation/{conversation_id} request received."
    )

    conversation = conversation_service.get_conversation(
        current_user.user_id,
        conversation_id,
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
    current_user: User = Depends(get_current_user),
):
    """
    Deletes a conversation.
    """

    logger.info(
        f"DELETE /conversation/{conversation_id} request received."
    )

    conversation_service.delete_conversation(
        current_user.user_id,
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
    current_user: User = Depends(get_current_user),
):
    """
    Creates a new branch from an existing branch.
    """

    logger.info(
        f"POST /conversation/{conversation_id}/fork request received."
    )

    branch = conversation_service.fork_branch(
        current_user.user_id,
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
    current_user: User = Depends(get_current_user),
):
    """
    Switches the active branch of a conversation.
    """

    logger.info(
        f"POST /conversation/{conversation_id}/switch request received."
    )

    branch = conversation_service.switch_branch(
        current_user.user_id,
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
    
    
@router.get(
    "/conversations",
    response_model=list[
        ConversationSummaryResponse
    ],
)
def get_all_conversations(
    current_user: User = Depends(
        get_current_user,
    ),
):
    """
    Returns all conversations
    belonging to the authenticated
    user.
    """

    logger.info(
        "GET /conversations request received."
    )

    conversations = (
        conversation_service.get_all_conversations(
            current_user.user_id,
        )
    )

    logger.info(
        "Conversations successfully retrieved."
    )

    return [
        ConversationSummaryResponse(
            conversation_id=conversation.conversation_id,
            title=conversation.title,
            active_branch_id=conversation.active_branch_id,
            created_at=conversation.created_at,
            updated_at=conversation.updated_at,
            branch_count=len(
                conversation.branches,
            ),
        )
        for conversation in conversations
    ]
    
    
@router.get(
    "/conversation/{conversation_id}/branches",
    response_model=BranchListResponse,
)
def get_branches(
    conversation_id: UUID,
    current_user: User = Depends(get_current_user),
):
    """
    Returns all branches of a conversation.
    """

    logger.info(
        f"GET /conversation/{conversation_id}/branches request received."
    )

    conversation = (
        conversation_service.get_conversation(
            current_user.user_id,
            conversation_id
        )
    )

    logger.info(
        "Branches successfully retrieved."
    )

    return BranchListResponse(
        branches=[
            BranchResponse(
                branch_id=branch.branch_id,
                parent_branch_id=branch.parent_branch_id,
                fork_message_id=branch.fork_message_id,
                head_message_id=branch.head_message_id,
                name=branch.name,
                active=(
                    branch.branch_id
                    == conversation.active_branch_id
                ),
            )
            for branch in conversation.branches.values()
        ]
    )
    
    
@router.delete(
"/conversation/{conversation_id}/branch/{branch_id}",
)
def delete_branch(
    conversation_id: UUID,
    branch_id: UUID,
    current_user: User = Depends(get_current_user),
):
    """
    Deletes a branch from a conversation.
    """

    logger.info(
        f"DELETE /conversation/{conversation_id}/branch/{branch_id} request received."
    )

    conversation_service.delete_branch(
        current_user.user_id,
        conversation_id=conversation_id,
        branch_id=branch_id,
    )

    logger.info(
        "Branch successfully deleted."
    )

    return {
        "message": "Branch deleted successfully."
    }
    
    
@router.post(
    "/conversation/{conversation_id}/documents",
)
def associate_documents(
    conversation_id: UUID,
    request: DocumentAssociationRequest,
    current_user: User = Depends(get_current_user),
):
    """
    Associates one or more documents
    with a conversation.
    """

    logger.info(
        "Associating documents with conversation %s.",
        conversation_id,
    )

    conversation = (
        conversation_service.associate_documents(
            current_user.user_id,
            conversation_id=conversation_id,
            document_ids=request.document_ids,
        )
    )

    return {
        "conversation_id": str(
            conversation.conversation_id,
        ),
        "document_ids": [
            str(document_id)
            for document_id
            in conversation.document_ids
        ],
    }
    
    
@router.get(
    "/conversation/{conversation_id}/documents",
)
def list_associated_documents(
    conversation_id: UUID,
    current_user: User = Depends(get_current_user),
):
    """
    Returns all documents
    associated with a conversation.
    """

    logger.info(
        "Retrieving associated documents."
    )

    documents = (
        conversation_service.list_associated_documents(
            current_user.user_id,
            conversation_id=conversation_id,
        )
    )

    return [
        {
            "document_id": str(
                document.document_id,
            ),
            "filename": (
                document.filename
            ),
            "file_type": (
                document.file_type
            ),
            "status": (
                document.status.value
            ),
            "page_count": (
                document.metadata.page_count
            ),
            "knowledge_record_count": (
                document.knowledge_record_count
            ),
        }
        for document in documents
    ]
    
    
@router.delete(
    "/conversation/{conversation_id}/documents/{document_id}",
)
def remove_document_association(
    conversation_id: UUID,
    document_id: UUID,
    current_user: User = Depends(get_current_user),
):
    """
    Removes a document association
    from a conversation.
    """

    logger.info(
        "Removing document association."
    )

    conversation = (
        conversation_service.remove_document_association(
            current_user.user_id,
            conversation_id=conversation_id,
            document_id=document_id,
        )
    )

    return {
        "message": (
            "Document association removed successfully."
        ),
        "conversation_id": str(
            conversation.conversation_id,
        ),
        "document_ids": [
            str(document_id)
            for document_id
            in conversation.document_ids
        ],
    }
    
    
@router.get(
    "/conversation/{conversation_id}/branches/{branch_id}/messages",
    response_model=BranchHistoryResponse,
)
def get_branch_history(
    conversation_id: UUID,
    branch_id: UUID,
    current_user: User = Depends(
        get_current_user,
    ),
):
    """
    Returns the complete message
    history of a branch.
    """

    logger.info(
        "Retrieving branch history."
    )

    messages = (
        conversation_service.get_branch_history(
            user_id=current_user.user_id,
            conversation_id=conversation_id,
            branch_id=branch_id,
        )
    )

    logger.info(
        "Branch history successfully retrieved."
    )

    return BranchHistoryResponse(
        messages=[
            MessageResponse(
                message_id=message.message_id,
                parent_message_id=(
                    message.parent_message_id
                ),
                branch_id=message.branch_id,
                role=message.role.value,
                content=message.content,
                timestamp=message.timestamp,
            )
            for message in messages
        ],
    )

