from app.ai.prompt_builder import PromptBuilder
from app.infrastructure.llm.llm_gateway import LLMGateway
from app.core.logger import logger
from app.conversation.schemas.chat import ChatResponse

class AIOrchestrator:
    """
    Coordinates the complete request execution workflow.
    """

    def __init__(self):
        self.llm_gateway = LLMGateway()

    def execute(self, prompt: str) -> ChatResponse:
        """
        Processes a user request and returns the LLM response.
        """
        
        logger.info("Forwarding prompt to LLM Gateway.")
        response = self.llm_gateway.generate_response(prompt)
        
        logger.info("Response received from LLM Gateway.")
        
        # Step 3: Return response
        return response