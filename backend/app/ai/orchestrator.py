from app.ai.prompt_builder import (
    PromptBuilder,
)
from app.conversation.models.branch import (
    Branch,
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
from app.memory.retrievers.memory_retriever import (
    MemoryRetriever,
)
from app.conversation.models.message import (
    Message,
)
from pathlib import Path
from uuid import UUID

class AIOrchestrator:
    """
    Coordinates the complete
    AI execution workflow.
    """

    def __init__(
        self,
    ) -> None:
        """
        Initializes the AI
        orchestrator.
        """

        self.llm_gateway = (
            LLMGateway()
        )

        self.prompt_builder = (
            PromptBuilder()
        )

        self.knowledge_retriever = (
            KnowledgeRetriever()
        )

        self.memory_retriever = (
            MemoryRetriever()
        )

    def execute(
        self,
        history: list[Message],
        branch: Branch,
        query: str,
        document_ids: list[UUID] | None = None
    ) -> ChatResponse:
        """
        Executes the complete
        RAG + Memory workflow.
        """

        logger.info(
            "Starting AI orchestration."
        )

        logger.info(
            "Retrieving relevant knowledge..."
        )

        knowledge = (
            self.knowledge_retriever.retrieve(
                query=query,
                document_ids=document_ids,
            )
        )

        logger.info(
            "Retrieving relevant memories..."
        )

        memories = (
            self.memory_retriever.retrieve(
                query=query,
                conversation_id=(
                    branch.conversation_id
                ),
                branch_id=(
                    branch.branch_id
                ),
            )
        )

        prompt = (
            self.prompt_builder.build_prompt(
                history=history,
                retrieved_knowledge=knowledge,
                retrieved_memories=memories,
            )
        )

        logger.info(
            "Retrieved %d relevant memories.",
            len(
                memories,
            ),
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