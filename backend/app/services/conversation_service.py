from agents.orchestrator_agent import AIOrchestrator
from core.logger import logger
from schemas.chat import ChatResponse


class ConversationService:
    """
    Handles all conversation-related operations.
    """

    def __init__(self):
        self.orchestrator = AIOrchestrator()

    def process_message(self, user_message: str) -> ChatResponse:
        """
        Processes a user's message and returns the AI response.

        Args:
            user_message (str): The user's input.

        Returns:
            ChatResponse: AI response containing the generated text and model information.
        """
        logger.info("Processing user message.")
        
        response = self.orchestrator.execute(user_message)

        logger.info("Returning AI response.")
        
        return response