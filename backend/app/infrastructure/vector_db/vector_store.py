from app.infrastructure.vector_db.chroma_store import (
    ChromaStore,
)


class VectorStore:
    """
    Gateway for vector database operations.
    """

    def __init__(
        self,
    ) -> None:
        """
        Initializes the vector store.
        """

        self.store = (
            ChromaStore()
        )

    def add(
        self,
        ids: list[str],
        embeddings: list[list[float]],
        documents: list[str],
        metadatas: list[dict],
    ) -> None:
        """
        Stores vectors.
        """

        self.store.add(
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
        Retrieves similar vectors.
        """

        return self.store.query(
            embedding=embedding,
            top_k=top_k,
        )

    def delete(
        self,
        ids: list[str],
    ) -> None:
        """
        Deletes vectors.
        """

        self.store.delete(
            ids=ids,
        )

    def count(
        self,
    ) -> int:
        """
        Returns the number of stored vectors.
        """

        return self.store.count()
    
    def delete_by_document_id(
        self,
        document_id: str,
    ) -> None:
        """
        Deletes all vectors belonging
        to a document.
        """

        self.store.delete_by_document_id(
            document_id
        )
        
    def clear(
        self,
    ) -> None:
        """
        Clears the vector database.
        """

        self.store.clear()