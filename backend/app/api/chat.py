from fastapi import APIRouter

from services.conversation_service import ConversationService
from schemas.chat import ChatRequest, ChatResponse
from core.logger import logger

router = APIRouter()

conversation_service = ConversationService()


@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    logger.info("POST /chat request received.")
    
    response = conversation_service.process_message(
        request.message
    )

    logger.info("Returning response to client.")

    return response