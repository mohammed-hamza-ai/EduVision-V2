import chromadb
from chromadb.api.models.Collection import (
    Collection,
)

from app.core.logger import (
    logger,
)
from app.core.config import settings

class ChromaStore:
    """
    Handles all interactions with ChromaDB.
    """

    def __init__(
        self,
    ) -> None:
        """
        Initializes the ChromaDB client and collection.
        """

        logger.info(
            "Connecting to ChromaDB..."
        )

        self.client = (
            chromadb.PersistentClient(
                path=settings.VECTOR_DB_PATH
            )
        )

        self.collection: Collection = (
            self.client.get_or_create_collection(
                name=settings.VECTOR_COLLECTION_NAME,
                metadata={
                    "hnsw:space": "cosine",
                },
            )
        )

        logger.info(
            "Connected to ChromaDB."
        )

    def add(
        self,
        ids: list[str],
        embeddings: list[list[float]],
        documents: list[str],
        metadatas: list[dict],
    ) -> None:
        """
        Stores vectors in ChromaDB.
        """

        self.collection.add(
            ids=ids,
            embeddings=embeddings,
            documents=documents,
            metadatas=metadatas,
        )

    def query(
        self,
        embedding: list[float],
        top_k: int,
    ):
        """
        Retrieves the most similar vectors.
        """

        return self.collection.query(
            query_embeddings=[
                embedding
            ],
            n_results=top_k,
        )

    def delete(
        self,
        ids: list[str],
    ) -> None:
        """
        Deletes vectors from ChromaDB.
        """

        self.collection.delete(
            ids=ids,
        )

    def count(
        self,
    ) -> int:
        """
        Returns the number of stored vectors.
        """

        return self.collection.count()
    
    def delete_by_document_id(
        self,
        document_id: str,
    ) -> None:
        """
        Deletes all vectors belonging
        to a document.
        """
        logger.info(
            "Removing existing vectors for document %s",
            document_id,
        )
        self.collection.delete(
            where={
                "document_id": document_id,
            },
        )
        
    def clear(self) -> None:

        logger.info(
            "Clearing ChromaDB collection..."
        )

        ids = self.collection.get()["ids"]

        if ids:

            self.collection.delete(
                ids=ids
            )

        logger.info(
            "ChromaDB collection cleared."
        )