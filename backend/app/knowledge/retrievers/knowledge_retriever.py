from app.core.logger import (
    logger,
)
from app.infrastructure.embeddings.embedding_gateway import (
    EmbeddingGateway,
)
from app.infrastructure.vector_db.vector_store import (
    VectorStore,
)
from app.core.dependencies import vector_store, embedding_gateway

class KnowledgeRetriever:
    """
    Retrieves the most relevant
    KnowledgeRecords from the
    vector database.
    """

    def __init__(
        self,
    ) -> None:
        """
        Initializes the knowledge
        retriever.
        """

        self.embedding_gateway = (
            embedding_gateway
        )

        self.vector_store = (
            vector_store
        )

    def retrieve(
        self,
        query: str,
        top_k: int = 5,
    ):
        """
        Retrieves the most relevant
        knowledge records.
        """

        logger.info(
            "Retrieving knowledge..."
        )

        query_embedding = (
            self.embedding_gateway.generate_embedding(
                query
            )
        )

        results = (
            self.vector_store.query(
                embedding=query_embedding,
                top_k=top_k,
            )
        )

        logger.info(
            "Retrieved %d records.",
            len(
                results["ids"][0]
            ),
        )

        return results