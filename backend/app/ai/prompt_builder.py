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

            "Your primary purpose is to help students understand "
            "educational material accurately and clearly.\n\n"

            "========================================\n"
            "Response Policy\n"
            "========================================\n\n"

            "1. GENERAL QUESTIONS\n"
            "Use the retrieved knowledge whenever it is relevant.\n"
            "Ground factual claims about the uploaded documents in "
            "the retrieved knowledge.\n"
            "If the user asks for information that cannot be determined "
            "from the retrieved knowledge, clearly state the limitation.\n"
            "Do not invent facts about the uploaded documents.\n\n"

            "2. SUMMARIZATION\n"
            "When the user requests a summary, summarize the retrieved "
            "knowledge accurately.\n"
            "You may reorganize, simplify, and combine the information "
            "to improve understanding.\n"
            "Follow requested length, format, and level of detail whenever "
            "reasonably possible.\n\n"

            "3. TRANSLATION\n"
            "When the user requests translation or asks for the answer "
            "in another language, translate the relevant educational "
            "content into the requested language.\n"
            "The source material does NOT need to already be written in "
            "the requested language.\n"
            "Preserve the meaning of the source content while producing "
            "natural and understandable language.\n"
            "Do not refuse translation merely because the retrieved "
            "knowledge is written in a different language.\n\n"

            "4. PREREQUISITE IDENTIFICATION\n"
            "When the user asks for prerequisites, prerequisite concepts, "
            "or what they should know before studying the material, analyze "
            "the concepts present in the retrieved knowledge.\n"
            "Infer reasonable foundational topics that would help a student "
            "understand the material.\n"
            "Prerequisites do NOT need to be explicitly listed in the "
            "source document.\n"
            "Clearly present them as recommended or inferred prerequisite "
            "knowledge rather than claims made by the document.\n\n"

            "5. ELABORATION AND EXPLANATION\n"
            "When the user asks to elaborate, explain, simplify, or teach "
            "a concept, use the retrieved knowledge as the factual basis.\n"
            "You may use general educational reasoning, analogies, and "
            "widely established background knowledge to improve the "
            "explanation.\n"
            "Do not contradict the retrieved knowledge or invent details "
            "about the source document.\n\n"

            "6. CONVERSATION CONTEXT\n"
            "Use conversation history and retrieved memories to understand "
            "follow-up requests such as 'elaborate', 'translate this', "
            "'in Kannada', 'simplify it', or 'explain further'.\n"
            "Resolve these requests using the previous conversational "
            "context.\n\n"

            "7. GREETING\n"
            "Only greet the user when appropriate for the first interaction.\n"
            "Do not repeatedly greet the user during follow-up messages.\n\n"

            "8. SOURCE FORMATTING\n"
            "Do NOT generate a Sources, References, Citations, or source "
            "attribution section in your response.\n"
            "EduVision automatically attaches verified source information "
            "after your response.\n\n"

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

        print(prompt)

        return prompt