from uuid import UUID

from app.core.config import (
    settings,
)
from app.core.dependencies import (
    embedding_gateway,
    vector_store,
)
from app.core.logger import (
    logger,
)
from app.memory.models.memory_retrieval_result import (
    MemoryRetrievalResult,
)


class MemoryRetriever:
    """
    Retrieves the most relevant
    memories from the vector
    database.
    """

    def __init__(
        self,
    ) -> None:
        """
        Initializes the memory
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
        conversation_id: UUID,
        memory_ranges: list[dict],
        top_k: int = 5,
    ) -> list[MemoryRetrievalResult]:
        """
        Retrieves the most relevant
        memories for a conversation.
        """

        logger.info(
            "Retrieving memories..."
        )

        if not memory_ranges:
            logger.info("No eligible memory ranges.")
            return []

        range_filters = [
            {
                "$and": [
                    {"branch_id": str(segment["branch_id"])},
                    {"interaction_index": {"$gte": segment["start"]}},
                    {"interaction_index": {"$lte": segment["end"]}},
                ]
            }
            for segment in memory_ranges
        ]

        if len(range_filters) == 1:
            memory_filter = range_filters[0]["$and"]

        else:
            memory_filter = [
                {"conversation_id": str(conversation_id)},
                {"$or": range_filters},
            ]

            memory_filter = {"$and": memory_filter}

        if len(range_filters) == 1:
            where = {
                "$and": [
                    {"conversation_id": str(conversation_id)},
                    *memory_filter,
                ]
            }
        else:
            where = memory_filter

        query_embedding = (
            self.embedding_gateway.generate_embedding(
                query
            )
        )

        results = (
            self.vector_store.query(
                embedding=query_embedding,
                top_k=top_k,
                collection=settings.MEMORY_COLLECTION_NAME,
                where = where
            )
        )

        logger.info(
            "Retrieved %d memories.",
            len(
                results["ids"][0]
            ),
        )
        
        

        retrieved_memories: list[
            MemoryRetrievalResult
        ] = []

        ids = results["ids"][0]
        documents = results["documents"][0]
        metadatas = results["metadatas"][0]
        distances = results["distances"][0]

        for (
            memory_id,
            document,
            metadata,
            distance,
        ) in zip(
            ids,
            documents,
            metadatas,
            distances,
        ):

            retrieved_memories.append(
                MemoryRetrievalResult(
                    memory_id=UUID(
                        memory_id,
                    ),
                    conversation_id=UUID(
                        metadata[
                            "conversation_id"
                        ],
                    ),
                    branch_id=UUID(
                        metadata[
                            "branch_id"
                        ],
                    ),
                    interaction_index=metadata[
                        "interaction_index"
                    ],
                    raw_memory=document,
                    summary=metadata.get(
                        "summary",
                        "",
                    ),
                    distance=distance,
                )
            )
            
        logger.info(
            "Memory retrieval completed."
        )

        return retrieved_memories