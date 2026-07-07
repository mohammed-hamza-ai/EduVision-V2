from app.conversation.models.message import (
    Message,
)
from app.knowledge.models.retrieval_result import (
    RetrievalResult,
)
from app.core.config import (
    settings,
)
from app.memory.models.memory_retrieval_result import (
    MemoryRetrievalResult,
)

class PromptBuilder:
    """
    Responsible for constructing
    the prompt sent to the LLM.
    """

    @staticmethod
    def build_prompt(
        history: list[Message],
        retrieved_knowledge: list[RetrievalResult],
        retrieved_memories: list[MemoryRetrievalResult],
    ) -> str:
        """
        Constructs the prompt for
        the LLM using the retrieved
        knowledge and conversation
        history.
        """

        prompt = (
            "You are EduVision, an AI educational assistant.\n\n"
            "only greet the user for the first message in the conversation, \n"
            "Answer the user's question using the retrieved "
            "knowledge whenever possible.\n"
            "If the retrieved knowledge is insufficient, "
            "clearly state that the information is unavailable "
            "instead of hallucinating.\n\n"
            "========================================\n"
            "Retrieved Knowledge\n"
            "========================================\n\n"
        )

        if retrieved_knowledge:

            for index, record in enumerate(
                retrieved_knowledge,
                start=1,
            ):

                prompt += (
                    f"Knowledge {index}\n"
                    f"Document: {record.filename}\n"
                    f"Source Number: {record.source_number}\n"
                    f"Chunk: {record.chunk_index}\n"
                    f"Summary:\n"
                    f"{record.summary}\n\n"
                    f"Keywords:\n"
                    f"{', '.join(record.keywords)}\n\n"
                    f"Content:\n"
                    f"{record.clean_text}\n\n"
                    "----------------------------------------\n\n"
                )

        else:

            prompt += (
                "No relevant knowledge was retrieved.\n\n"
            )
            
        prompt += (
            "========================================\n"
            "Retrieved Memories\n"
            "========================================\n\n"
        )

        if retrieved_memories:

            for index, memory in enumerate(
                retrieved_memories,
                start=1,
            ):

                prompt += (
                    f"Memory {index}\n"
                    f"Interaction: {memory.interaction_index}\n"
                    f"Summary:\n"
                    f"{memory.summary}\n\n"
                    f"Memory:\n"
                    f"{memory.raw_memory}\n\n"
                    "----------------------------------------\n\n"
                )

        else:

            prompt += (
                "No relevant memories were retrieved.\n\n"
            )

        prompt += (
            "========================================\n"
            "Conversation History\n"
            "========================================\n\n"
        )

        recent_history = history[
            -settings.RECENT_HISTORY_LIMIT:
        ] if settings.RECENT_HISTORY_LIMIT > 0 else []

        for message in recent_history:

            role = (
                message.role.value.capitalize()
            )

            prompt += (
                f"{role}: "
                f"{message.content}\n"
            )

        prompt += (
            "\n========================================\n"
            "Assistant Response\n"
            "========================================\n\n"
            "Assistant:"
        )

        return prompt