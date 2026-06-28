from core.prompt_builder import PromptBuilder
from core.llm_gateway import LLMGateway
from core.logger import logger
from schemas.chat import ChatResponse

class AIOrchestrator:
    """
    Coordinates the complete request execution workflow.
    """

    def __init__(self):
        self.llm_gateway = LLMGateway()

    def execute(self, user_message: str) -> ChatResponse:
        """
        Processes a user request and returns the LLM response.
        """

        # Step 1: Build the prompt
        prompt = PromptBuilder.build_prompt(user_message)
        logger.info("Prompt successfully built.")

        # Step 2: Send prompt to the LLM
        logger.info("Forwarding prompt to LLM Gateway.")
        response = self.llm_gateway.generate_response(prompt)
        
        logger.info("Response received from LLM Gateway.")
        
        # Step 3: Return response
        return response