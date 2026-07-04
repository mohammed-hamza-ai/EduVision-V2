from app.core.dependencies import (
    embedding_gateway,
)
from app.core.logger import (
    logger,
)
from app.memory.models.memory_record import (
    MemoryRecord,
)


class MemoryEmbedder:
    """
    Generates vector embeddings
    for MemoryRecords.
    """

    def __init__(
        self,
    ) -> None:
        """
        Initializes the memory
        embedder.
        """

        self.embedding_gateway = (
            embedding_gateway
        )

    def embed(
        self,
        memory_records: list[MemoryRecord],
    ) -> list[MemoryRecord]:
        """
        Generates embeddings for
        all MemoryRecords.
        """

        logger.info(
            "Generating memory embeddings..."
        )

        for record in memory_records:

            text = (
                f"Summary:\n"
                f"{record.summary or ''}\n\n"
                f"Interaction:\n"
                f"{record.raw_memory}"
            )

            record.embedding = (
                self.embedding_gateway.generate_embedding(
                    text
                )
            )

        logger.info(
            "Generated embeddings for %d memory records.",
            len(
                memory_records
            ),
        )

        logger.info(
            "Memory embedding generation completed."
        )

        return memory_records