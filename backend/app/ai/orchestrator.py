from app.ai.prompt_builder import (
    PromptBuilder,
)
from app.conversation.models.message import (
    Message,
)
from app.conversation.schemas.chat import (
    ChatResponse,
)
from app.core.logger import (
    logger,
)
from app.infrastructure.llm.llm_gateway import (
    LLMGateway,
)
from app.knowledge.retrievers.knowledge_retriever import (
    KnowledgeRetriever,
)


class AIOrchestrator:
    """
    Coordinates the complete
    request execution workflow.
    """

    def __init__(
        self,
    ) -> None:
        """
        Initializes the AI
        orchestrator.
        """

        self.prompt_builder = (
            PromptBuilder()
        )

        self.knowledge_retriever = (
            KnowledgeRetriever()
        )

        self.llm_gateway = (
            LLMGateway()
        )

    def execute(
        self,
        history: list[Message],
    ) -> ChatResponse:
        """
        Executes the complete
        RAG workflow.
        """

        logger.info(
            "Starting AI orchestration."
        )

        user_query = (
            history[-1].content
        )

        logger.info(
            "Retrieving relevant knowledge..."
        )

        retrieved_knowledge = (
            self.knowledge_retriever.retrieve(
                query=user_query,
                top_k=5,
            )
        )

        logger.info(
            "Retrieved %d knowledge records.",
            len(
                retrieved_knowledge
            ),
        )

        prompt = (
            self.prompt_builder.build_prompt(
                history=history,
                retrieved_knowledge=retrieved_knowledge,
            )
        )

        logger.info(
            "Sending prompt to LLM..."
        )

        response = (
            self.llm_gateway.generate_response(
                prompt
            )
        )

        logger.info(
            "LLM response received."
        )

        return response