from app.core.dependencies import (
    vector_store,
)
from app.core.logger import (
    logger,
)
from app.memory.models.memory_record import (
    MemoryRecord,
)
from app.core.config import Settings

class MemoryIndexer:
    """
    Indexes MemoryRecords into
    the vector database.
    """

    def __init__(
        self,
    ) -> None:
        """
        Initializes the memory
        indexer.
        """

        self.vector_store = (
            vector_store
        )

    def index(
        self,
        memory_records: list[MemoryRecord],
    ) -> None:
        """
        Indexes all memory
        records.
        """

        logger.info(
            "Indexing memory records..."
        )

        for record in memory_records:

            document = (
                f"Summary:\n"
                f"{record.summary or ''}\n\n"
                f"Interaction:\n"
                f"{record.raw_memory}"
            )

            metadata = {
                "conversation_id": str(
                    record.conversation_id,
                ),
                "branch_id": str(
                    record.branch_id,
                ),
                "interaction_index": (
                    record.interaction_index
                ),
                "summary": (
                    record.summary or ""
                ),
            }

            self.vector_store.add(
                record_id=str(
                    record.memory_id,
                ),
                embedding=record.embedding,
                document=document,
                metadata=metadata,
                collection=Settings.MEMORY_COLLECTION_NAME,
            )

        logger.info(
            "Indexed %d memory records.",
            len(
                memory_records,
            ),
        )