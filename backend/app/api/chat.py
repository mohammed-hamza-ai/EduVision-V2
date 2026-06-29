from fastapi import APIRouter

from services.dependencies import conversation_service
from schemas.chat import ChatRequest, ChatResponse
from core.logger import logger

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