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
        collection: str,
    ) -> None:
        """
        Stores vectors.
        """
        
        self.store.add(
            ids=ids,
            embeddings=embeddings,
            documents=documents,
            metadatas=metadatas,
            collection=collection,
        )

    def query(
        self,
        embedding: list[float],
        top_k: int,
        collection: str,
        where: dict | None = None,
    ):
        """
        Retrieves similar vectors.
        """

        return self.store.query(
            embedding=embedding,
            top_k=top_k,
            collection=collection,
            where=where,
        )

    def delete(
        self,
        ids: list[str],
        collection: str,
    ) -> None:
        """
        Deletes vectors.
        """

        self.store.delete(
            ids=ids,
            collection=collection,
        )

    def count(
        self,
        collection: str,
    ) -> int:
        """
        Returns the number of stored vectors.
        """

        return self.store.count(collection=collection)
    
    def delete_by_document_id(
        self,
        document_id: str,
        collection: str,
    ) -> None:
        """
        Deletes all vectors belonging
        to a document.
        """

        self.store.delete_by_document_id(
            document_id=document_id,
            collection=collection,
        )
        
    def clear(
        self,
        collection: str,
    ) -> None:
        """
        Clears the vector database.
        """

        self.store.clear(collection=collection)
        
    
    def delete_by_conversation_id(
        self,
        conversation_id: str,
        collection: str,
    ) -> None:
        """
        Deletes all vectors belonging
        to a conversation.
        """

        self.store.delete_by_conversation_id(
            conversation_id=conversation_id,
            collection=collection,
        )
        
    
    def delete_by_branch_id(
        self,
        branch_id: str,
        collection: str,
    ) -> None:
        """
        Deletes all vectors belonging
        to a branch.
        """

        self.store.delete_by_branch_id(
            branch_id=branch_id,
            collection=collection,
        )