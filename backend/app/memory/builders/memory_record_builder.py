from app.conversation.models.message import (
    Message,
)
from app.core.logger import (
    logger,
)
from app.memory.models.memory_record import (
    MemoryRecord,
)


class MemoryRecordBuilder:
    """
    Builds MemoryRecords from
    conversation interactions.
    """

    def build(
        self,
        conversation_id,
        branch_id,
        interaction_index: int,
        user_message: Message,
        assistant_message: Message,
    ) -> MemoryRecord:
        """
        Creates a MemoryRecord from
        one user-assistant interaction.
        """

        logger.info(
            "Building memory record..."
        )

        raw_memory = (
            f"User: {user_message.content}\n\n"
            f"Assistant: {assistant_message.content}"
        )

        memory_record = (
            MemoryRecord(
                conversation_id=conversation_id,
                branch_id=branch_id,
                user_message_id=user_message.message_id,
                assistant_message_id=assistant_message.message_id,
                interaction_index=interaction_index,
                raw_memory=raw_memory,
                clean_memory=raw_memory,
            )
        )

        logger.info(
            "Memory record created."
        )

        return memory_record