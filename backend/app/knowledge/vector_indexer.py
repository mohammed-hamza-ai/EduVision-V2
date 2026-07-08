import json

from app.core.logger import (
    logger,
)
from app.infrastructure.vector_db.vector_store import (
    VectorStore,
)
from app.knowledge.models.knowledge_record import (
    KnowledgeRecord,
)
from app.core.dependencies import vector_store
from app.core.config import Settings

class VectorIndexer:
    """
    Indexes KnowledgeRecords in the
    vector database.
    """

    def __init__(
        self,
    ) -> None:
        """
        Initializes the vector indexer.
        """

        self.vector_store = (
            vector_store
        )

    def index(
        self,
        knowledge_records: list[KnowledgeRecord],
    ) -> list[KnowledgeRecord]:
        """
        Stores KnowledgeRecords in
        the vector database.
        """
        # --------------------------
        # Delete previous vectors, we had made changes here
        # --------------------------
        logger.info(
            "Removing existing vectors for document..."
        )
        
        
        
        self.vector_store.clear(
            collection=Settings.KNOWLEDGE_COLLECTION_NAME,
        )
        self.vector_store.clear(
            collection=Settings.MEMORY_COLLECTION_NAME,
        )
        
        
        
        self.vector_store.delete_by_document_id(
            document_id=str(
                knowledge_records[0].document_id,
            ),
            collection=Settings.KNOWLEDGE_COLLECTION_NAME,
        )
        # --------------------------
        # Continue indexing
        # --------------------------
        logger.info(
            "Indexing knowledge records..."
        )

        ids: list[str] = []

        embeddings: list[list[float]] = []

        documents: list[str] = []

        metadatas: list[dict] = []

        for record in knowledge_records:

            ids.append(
                str(
                    record.record_id
                )
            )

            embeddings.append(
                record.embedding
            )

            documents.append(
                record.clean_text
            )

            metadatas.append(
                {
                    "record_id": str(record.record_id),
                    "document_id": str(
                        record.document_id
                    ),
                    "filename": record.filename,
                    "source_type": record.source_type,
                    "source_number": record.source_number,
                    "chunk_index": record.chunk_index,
                    "summary": record.summary,
                    "keywords": json.dumps(
                        record.keywords
                    ),
                }
            )

        self.vector_store.add(
            ids=ids,
            embeddings=embeddings,
            documents=documents,
            metadatas=metadatas,
            collection=Settings.KNOWLEDGE_COLLECTION_NAME,
        )

        logger.info(
            "Indexed %d knowledge records.",
            len(
                knowledge_records
            ),
        )

        logger.info(
            "Records in ChromaDB: %d",
            self.vector_store.count(collection=Settings.KNOWLEDGE_COLLECTION_NAME),
        )
        return knowledge_records