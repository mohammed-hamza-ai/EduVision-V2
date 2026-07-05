from app.core.config import (
    settings,
)
from app.core.dependencies import (
    vector_store,
)
from app.core.logger import (
    logger,
)
from app.memory.models.memory_record import (
    MemoryRecord,
)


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

        ids = []
        embeddings = []
        documents = []
        metadatas = []

        for record in memory_records:

            ids.append(
                str(record.memory_id)
            )

            embeddings.append(
                record.embedding
            )

            documents.append(
                f"Summary:\n"
                f"{record.summary or ''}\n\n"
                f"Interaction:\n"
                f"{record.raw_memory}"
            )

            metadatas.append(
                {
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
            )

        self.vector_store.add(
            ids=ids,
            embeddings=embeddings,
            documents=documents,
            metadatas=metadatas,
            collection=(
                settings.MEMORY_COLLECTION_NAME
            ),
        )

        logger.info(
            "Indexed %d memory records.",
            len(
                memory_records,
            ),
        )