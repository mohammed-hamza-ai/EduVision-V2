from app.core.logger import (
    logger,
)
from app.infrastructure.embeddings.embedding_gateway import (
    EmbeddingGateway,
)
from app.knowledge.models.knowledge_record import (
    KnowledgeRecord,
)
from app.core.dependencies import (
    embedding_gateway,
)

class KnowledgeEmbedder:
    """
    Generates embeddings for KnowledgeRecords.
    """

    def __init__(
        self,
    ) -> None:
        """
        Initializes the knowledge embedder.
        """

        self.embedding_gateway = (
            embedding_gateway
        )

    def embed(
        self,
        knowledge_records: list[KnowledgeRecord],
    ) -> list[KnowledgeRecord]:
        """
        Generates embeddings for all
        KnowledgeRecords.
        """

        logger.info(
            f"Generated embeddings for "
            f"{len(knowledge_records)} "
            "knowledge records."
        )

        for record in knowledge_records:

            record.embedding = (
                self.embedding_gateway.generate_embedding(
                    record.clean_text
                )
            )

        logger.info(
            "Embedding generation completed."
        )

        return knowledge_records