import chromadb
from chromadb.api.models.Collection import (
    Collection,
)

from app.core.config import (
    settings,
)
from app.core.logger import (
    logger,
)


class ChromaStore:
    """
    Handles all interactions
    with ChromaDB.
    """

    def __init__(
        self,
    ) -> None:
        """
        Initializes the ChromaDB
        client.
        """

        logger.info(
            "Connecting to ChromaDB..."
        )

        self.client = (
            chromadb.PersistentClient(
                path=settings.VECTOR_DB_PATH,
            )
        )

        logger.info(
            "Connected to ChromaDB."
        )

    def get_collection(
        self,
        collection: str,
    ) -> Collection:
        """
        Returns the requested
        ChromaDB collection.
        """

        return (
            self.client.get_or_create_collection(
                name=collection,
                metadata={
                    "hnsw:space": "cosine",
                },
            )
        )

    def add(
        self,
        ids: list[str],
        embeddings: list[list[float]],
        documents: list[str],
        metadatas: list[dict],
        collection: str,
    ) -> None:
        """
        Stores vectors in
        ChromaDB.
        """

        self.get_collection(
            collection
        ).add(
            ids=ids,
            embeddings=embeddings,
            documents=documents,
            metadatas=metadatas,
        )

    def query(
        self,
        embedding: list[float],
        top_k: int,
        collection: str,
        where: dict | None = None,
    ):
        """
        Retrieves the most
        similar vectors.
        """

        return (
            self.get_collection(
                collection
            ).query(
                query_embeddings=[
                    embedding,
                ],
                n_results=top_k,
                where=where,
            )
        )

    def delete(
        self,
        ids: list[str],
        collection: str,
    ) -> None:
        """
        Deletes vectors from
        ChromaDB.
        """

        self.get_collection(
            collection
        ).delete(
            ids=ids,
        )

    def count(
        self,
        collection: str,
    ) -> int:
        """
        Returns the number of
        stored vectors.
        """

        return (
            self.get_collection(
                collection
            ).count()
        )

    def delete_by_document_id(
        self,
        document_id: str,
        collection: str,
    ) -> None:
        """
        Deletes all vectors
        belonging to a document.
        """

        logger.info(
            "Removing existing vectors "
            "for document %s",
            document_id,
        )

        self.get_collection(
            collection
        ).delete(
            where={
                "document_id": document_id,
            },
        )

    def clear(
        self,
        collection: str,
    ) -> None:
        """
        Clears the specified
        ChromaDB collection.
        """

        logger.info(
            "Clearing ChromaDB collection..."
        )

        chroma_collection = (
            self.get_collection(
                collection
            )
        )

        ids = (
            chroma_collection.get()[
                "ids"
            ]
        )

        if ids:

            chroma_collection.delete(
                ids=ids,
            )

        logger.info(
            "ChromaDB collection cleared."
        )
        
        
    def delete_by_conversation_id(
        self,
        conversation_id: str,
        collection: str,
    ) -> None:
        """
        Deletes all memory vectors
        belonging to a conversation.
        """

        logger.info(
            "Deleting memory vectors for conversation %s",
            conversation_id,
        )

        self.get_collection(
            collection,
        ).delete(
            where={
                "conversation_id": conversation_id,
            },
        )
        
        
    def delete_by_branch_id(
        self,
        branch_id: str,
        collection: str,
    ) -> None:
        """
        Deletes all memory vectors
        belonging to a branch.
        """

        logger.info(
            "Deleting memory vectors for branch %s",
            branch_id,
        )

        self.get_collection(
            collection,
        ).delete(
            where={
                "branch_id": branch_id,
            },
        )