from fastapi import APIRouter

from app.conversation.services.container import conversation_service
from app.conversation.schemas.chat import ChatRequest, ChatResponse
from app.core.logger import logger
from fastapi import (
    Depends,
)

from app.auth.dependencies.auth_dependency import (
    get_current_user,
)
from app.users.models.user import (
    User,
)

router = APIRouter()


@router.post(
    "/chat",
    response_model=ChatResponse,
)
def chat(
    request: ChatRequest,
    current_user: User = Depends(
        get_current_user,
    ),
):
    """
    Processes a chat message.
    """

    logger.info(
        "POST /chat request received."
    )

    response = (
        conversation_service.process_message(
            current_user.user_id,
            conversation_id=request.conversation_id,
            user_message=request.message,
        )
    )

    logger.info(
        "Returning response to client."
    )

    return response