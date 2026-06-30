from fastapi import APIRouter

from app.conversation.services.container import conversation_service
from app.conversation.schemas.chat import ChatRequest, ChatResponse
from app.core.logger import logger

router = APIRouter()




@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    logger.info("POST /chat request received.")
    
    response = conversation_service.process_message(
    conversation_id=request.conversation_id,
    user_message=request.message,
    )

    logger.info("Returning response to client.")

    return response