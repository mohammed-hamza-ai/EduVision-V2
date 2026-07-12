from uuid import UUID

from app.conversation.models.conversation import (
    Conversation,
)
from app.infrastructure.database.database import (
    database,
)


class ConversationStore:
    """
    Persistent SQLite storage
    for conversations.
    """

    def save(
        self,
        conversation: Conversation,
    ) -> None:
        """
        Saves a new conversation.
        """

        with database.connect() as connection:

            connection.execute(
                """
                INSERT INTO conversations (
                    conversation_id,
                    user_id,
                    data
                )
                VALUES (?, ?, ?)
                """,
                (
                    str(
                        conversation.conversation_id
                    ),
                    str(
                        conversation.user_id
                    ),
                    conversation.model_dump_json(),
                ),
            )

    def get(
        self,
        conversation_id: UUID,
    ) -> Conversation | None:
        """
        Returns a conversation by ID.
        """

        with database.connect() as connection:

            row = connection.execute(
                """
                SELECT data
                FROM conversations
                WHERE conversation_id = ?
                """,
                (
                    str(
                        conversation_id
                    ),
                ),
            ).fetchone()

        if row is None:
            return None

        return Conversation.model_validate_json(
            row["data"],
        )

    def update(
        self,
        conversation: Conversation,
    ) -> None:
        """
        Updates an existing conversation.
        """

        with database.connect() as connection:

            connection.execute(
                """
                UPDATE conversations
                SET
                    user_id = ?,
                    data = ?
                WHERE conversation_id = ?
                """,
                (
                    str(
                        conversation.user_id
                    ),
                    conversation.model_dump_json(),
                    str(
                        conversation.conversation_id
                    ),
                ),
            )

    def delete(
        self,
        conversation_id: UUID,
    ) -> None:
        """
        Deletes a conversation.
        """

        with database.connect() as connection:

            connection.execute(
                """
                DELETE FROM conversations
                WHERE conversation_id = ?
                """,
                (
                    str(
                        conversation_id
                    ),
                ),
            )

    def list_all(
        self,
    ) -> list[Conversation]:
        """
        Returns all conversations.
        """

        with database.connect() as connection:

            rows = connection.execute(
                """
                SELECT data
                FROM conversations
                """
            ).fetchall()

        return [
            Conversation.model_validate_json(
                row["data"],
            )
            for row in rows
        ]

    def exists(
        self,
        conversation_id: UUID,
    ) -> bool:
        """
        Returns True if the
        conversation exists.
        """

        with database.connect() as connection:

            row = connection.execute(
                """
                SELECT 1
                FROM conversations
                WHERE conversation_id = ?
                """,
                (
                    str(
                        conversation_id
                    ),
                ),
            ).fetchone()

        return row is not None


conversation_store = (
    ConversationStore()
)