from uuid import UUID

from app.conversation.models.message import (
    Message,
)
from app.core.logger import (
    logger,
)
from app.memory.builders.memory_record_builder import (
    MemoryRecordBuilder,
)
from app.memory.embedders.memory_embedder import (
    MemoryEmbedder,
)
from app.memory.enrichers.summary_enricher import (
    MemorySummaryEnricher,
)
from app.memory.indexers.memory_indexer import (
    MemoryIndexer,
)


class MemoryService:
    """
    Orchestrates the complete
    memory creation pipeline.
    """

    def __init__(
        self,
    ) -> None:
        """
        Initializes the memory
        pipeline.
        """

        self.record_builder = (
            MemoryRecordBuilder()
        )

        self.summary_enricher = (
            MemorySummaryEnricher()
        )

        self.embedder = (
            MemoryEmbedder()
        )

        self.indexer = (
            MemoryIndexer()
        )

    def process_interaction(
        self,
        conversation_id: UUID,
        branch_id: UUID,
        interaction_index: int,
        user_message: Message,
        assistant_message: Message,
    ) -> None:
        """
        Converts the latest user-
        assistant interaction into
        long-term memory.
        """

        logger.info(
            "Processing memory interaction..."
        )

        memory_record = (
            self.record_builder.build(
                conversation_id=conversation_id,
                branch_id=branch_id,
                interaction_index=interaction_index,
                user_message=user_message,
                assistant_message=assistant_message,
            )
        )

        memory_records = [
            memory_record
        ]

        memory_records = (
            self.summary_enricher.enrich(
                memory_records
            )
        )

        memory_records = (
            self.embedder.embed(
                memory_records
            )
        )

        self.indexer.index(
            memory_records
        )

        logger.info(
            "Memory interaction indexed."
        )