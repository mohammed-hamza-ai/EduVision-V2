from uuid import UUID

from app.knowledge.models.document import (
    Document,
)


class DocumentStore:
    """
    In-memory storage for
    documents.

    Replaces the database
    during early development.
    """

    def __init__(
        self,
    ) -> None:
        """
        Initializes the document
        store.
        """

        self._documents: dict[
            UUID,
            Document,
        ] = {}

    def save(
        self,
        document: Document,
    ) -> None:
        """
        Saves a new document.
        """

        self._documents[
            document.document_id
        ] = document

    def get(
        self,
        document_id: UUID,
    ) -> Document | None:
        """
        Returns a document by
        its ID.
        """

        return self._documents.get(
            document_id,
        )

    def update(
        self,
        document: Document,
    ) -> None:
        """
        Updates an existing
        document.
        """

        self._documents[
            document.document_id
        ] = document

    def delete(
        self,
        document_id: UUID,
    ) -> None:
        """
        Deletes a document.
        """

        self._documents.pop(
            document_id,
            None,
        )

    def list_all(
        self,
    ) -> list[Document]:
        """
        Returns all stored
        documents.
        """

        return list(
            self._documents.values()
        )

    def exists(
        self,
        document_id: UUID,
    ) -> bool:
        """
        Returns True if the
        document exists.
        """

        return (
            document_id
            in self._documents
        )

    def count(
        self,
    ) -> int:
        """
        Returns the total number
        of stored documents.
        """

        return len(
            self._documents
        )

    def clear(
        self,
    ) -> None:
        """
        Removes all stored
        documents.
        """

        self._documents.clear()

    def get_by_filename(
        self,
        filename: str,
    ) -> Document | None:
        """
        Returns the first document
        matching the filename.
        """

        for document in (
            self._documents.values()
        ):

            if (
                document.filename
                == filename
            ):

                return document

        return None


document_store = (
    DocumentStore()
)