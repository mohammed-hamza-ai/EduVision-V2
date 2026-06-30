from uuid import UUID

from app.conversation.models.conversation import Conversation


class ConversationStore:
    """
    In-memory storage for conversations.
    Replaces the database during early development.
    """

    def __init__(self):
        self._conversations: dict[UUID, Conversation] = {}

    def save(self, conversation: Conversation) -> None:
        """
        Saves a new conversation.
        """

        self._conversations[conversation.conversation_id] = conversation

    def get(self, conversation_id: UUID) -> Conversation | None:
        """
        Returns a conversation by its ID.
        """

        return self._conversations.get(conversation_id)

    def update(self, conversation: Conversation) -> None:
        """
        Updates an existing conversation.
        """

        self._conversations[conversation.conversation_id] = conversation

    def delete(self, conversation_id: UUID) -> None:
        """
        Deletes a conversation.
        """

        self._conversations.pop(conversation_id, None)

    def list_all(self) -> list[Conversation]:
        """
        Returns all stored conversations.
        """

        return list(self._conversations.values())
    
    def exists(self, conversation_id: UUID) -> bool:
        """
        Returns True if the conversation exists.
        """

        return conversation_id in self._conversations
    
conversation_store = ConversationStore()