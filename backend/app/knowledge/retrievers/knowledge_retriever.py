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
import json
from uuid import UUID

from app.knowledge.models.retrieval_result import (
    RetrievalResult,
)
from app.core.config import Settings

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
        document_ids: list[UUID] | None = None,
        top_k: int = 5,
    ) -> list[RetrievalResult]:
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

        where = None

        if not document_ids:

            logger.info(
                "No knowledge sources associated with conversation."
            )

            return []
        
        
        if document_ids:

            where = {
                "document_id": {
                    "$in": [
                        str(document_id)
                        for document_id in document_ids
                    ]
                }
            }
            
        results = (
            self.vector_store.query(
                embedding=query_embedding,
                top_k=top_k,
                collection=Settings.KNOWLEDGE_COLLECTION_NAME,
                where=where,
            )
        )

        logger.info(
            "Retrieved %d records.",
            len(
                results["ids"][0]
            ),
        )
        
        retrieved_records: list[RetrievalResult] = []

        for i in range(
            len(results["ids"][0])
        ):

            metadata = (
                results["metadatas"][0][i]
            )

            retrieved_records.append(
                RetrievalResult(
                    record_id=UUID(
                        results["ids"][0][i]
                    ),
                    document_id=UUID(
                        metadata["document_id"]
                    ),
                    filename=metadata[
                        "filename"
                    ],
                    source_type=metadata[
                        "source_type"
                    ],
                    source_number=metadata[
                        "source_number"
                    ],
                    chunk_index=metadata[
                        "chunk_index"
                    ],
                    clean_text=results[
                        "documents"
                    ][0][i],
                    summary=metadata[
                        "summary"
                    ],
                    keywords=json.loads(
                        metadata[
                            "keywords"
                        ]
                    ),
                    distance=results[
                        "distances"
                    ][0][i],
                )
            )

        return retrieved_records