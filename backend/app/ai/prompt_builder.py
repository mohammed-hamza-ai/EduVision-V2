from app.conversation.models.message import (
    Message,
)
from app.knowledge.models.retrieval_result import (
    RetrievalResult,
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
    ) -> str:
        """
        Constructs the prompt for
        the LLM using the retrieved
        knowledge and conversation
        history.
        """

        prompt = (
            "You are EduVision, an AI educational assistant.\n\n"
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
            "Conversation History\n"
            "========================================\n\n"
        )

        for message in history:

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