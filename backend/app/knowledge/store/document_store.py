from uuid import UUID

from app.infrastructure.database.database import (
    database,
)
from app.knowledge.models.document import (
    Document,
)


class DocumentStore:
    """
    Persistent SQLite storage
    for documents.
    """

    def save(
        self,
        document: Document,
    ) -> None:
        """
        Saves a document.
        """

        with database.connect() as connection:

            connection.execute(
                """
                INSERT INTO documents (
                    document_id,
                    user_id,
                    filename,
                    data
                )
                VALUES (?, ?, ?, ?)
                """,
                (
                    str(document.document_id),
                    str(document.user_id),
                    document.filename,
                    document.model_dump_json(),
                ),
            )

    def get(
        self,
        document_id: UUID,
    ) -> Document | None:
        """
        Returns a document by ID.
        """

        with database.connect() as connection:

            row = connection.execute(
                """
                SELECT data
                FROM documents
                WHERE document_id = ?
                """,
                (
                    str(document_id),
                ),
            ).fetchone()

        if row is None:
            return None

        return Document.model_validate_json(
            row["data"],
        )

    def update(
        self,
        document: Document,
    ) -> None:
        """
        Updates a document.
        """

        with database.connect() as connection:

            connection.execute(
                """
                UPDATE documents
                SET
                    user_id = ?,
                    filename = ?,
                    data = ?
                WHERE document_id = ?
                """,
                (
                    str(document.user_id),
                    document.filename,
                    document.model_dump_json(),
                    str(document.document_id),
                ),
            )

    def delete(
        self,
        document_id: UUID,
    ) -> None:
        """
        Deletes a document.
        """

        with database.connect() as connection:

            connection.execute(
                """
                DELETE FROM documents
                WHERE document_id = ?
                """,
                (
                    str(document_id),
                ),
            )

    def list_all(
        self,
    ) -> list[Document]:
        """
        Returns all documents.
        """

        with database.connect() as connection:

            rows = connection.execute(
                """
                SELECT data
                FROM documents
                """
            ).fetchall()

        return [
            Document.model_validate_json(
                row["data"],
            )
            for row in rows
        ]

    def exists(
        self,
        document_id: UUID,
    ) -> bool:

        with database.connect() as connection:

            row = connection.execute(
                """
                SELECT 1
                FROM documents
                WHERE document_id = ?
                """,
                (
                    str(document_id),
                ),
            ).fetchone()

        return row is not None

    def count(
        self,
    ) -> int:

        with database.connect() as connection:

            row = connection.execute(
                """
                SELECT COUNT(*) AS count
                FROM documents
                """
            ).fetchone()

        return row["count"]

    def clear(
        self,
    ) -> None:

        with database.connect() as connection:

            connection.execute(
                """
                DELETE FROM documents
                """
            )

    def get_by_filename(
        self,
        filename: str,
    ) -> Document | None:

        with database.connect() as connection:

            row = connection.execute(
                """
                SELECT data
                FROM documents
                WHERE filename = ?
                LIMIT 1
                """,
                (
                    filename,
                ),
            ).fetchone()

        if row is None:
            return None

        return Document.model_validate_json(
            row["data"],
        )


document_store = DocumentStore()