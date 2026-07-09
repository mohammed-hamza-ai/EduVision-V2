from app.ai.orchestrator import AIOrchestrator
from app.core.logger import logger
from app.conversation.schemas.chat import ChatResponse
from uuid import UUID
from app.core.constants import (
    CONVERSATION_NOT_FOUND_ERROR,
)
from app.conversation.services.branch_manager import BranchManager
from app.conversation.services.message_service import MessageService
from app.conversation.models.branch import Branch
from app.conversation.models.conversation import Conversation
from app.conversation.storage.conversation_store import conversation_store
from app.conversation.models.message import MessageRole
from app.ai.prompt_builder import PromptBuilder
from app.core.exceptions import EduVisionError
from app.memory.services.memory_service import MemoryService
from app.core.dependencies import (
    vector_store,
)
from app.knowledge.services.document_manager import (
    DocumentManager,
)
from app.core.config import (
    settings,
)
from app.knowledge.models.document import Document


class ConversationService:
    """
    Handles all conversation-related operations.
    """

    def __init__(self):
        self.store = conversation_store
        self.branch_manager = BranchManager()
        self.message_service = MessageService()
        self.memory_service = MemoryService()
        self.orchestrator = AIOrchestrator()
        self.prompt_builder = PromptBuilder()
        self.vector_store = vector_store
        self.document_manager = DocumentManager()

    def _get_conversation(
        self,
        conversation_id: UUID,
    ) -> Conversation:
        """
        Retrieves a conversation from the conversation store.
        """

        logger.debug(
            f"Retrieving conversation: {conversation_id}"
        )

        conversation = self.store.get(
            conversation_id
        )

        if conversation is None:
            logger.error(
                f"Conversation not found: {conversation_id}"
            )
            raise EduVisionError(
                CONVERSATION_NOT_FOUND_ERROR,
                status_code=404,
            )

        return conversation
    

    def process_message(
    self,
    conversation_id: UUID,
    user_message: str,
) -> ChatResponse:
        """
        Processes a user's message
        and returns the AI response.
        """

        logger.info(
            "Processing user message."
        )

        conversation = (
            self._get_conversation(
                conversation_id
            )
        )

        branch = (
            self.branch_manager.get_active_branch(
                conversation
            )
        )

        logger.debug(
            "Using active branch: %s",
            branch.branch_id,
        )

        logger.debug(
            "Storing user message."
        )

        self.message_service.add_message(
            conversation=conversation,
            branch_id=branch.branch_id,
            role=MessageRole.USER,
            content=user_message,
        )

        logger.info(
            "Processing conversation request."
        )

        history = (
            self.message_service.get_branch_history(
                conversation,
                branch.branch_id,
            )
        )
        
        response = (
            self.orchestrator.execute(
                history=history,
                branch=branch,
                query=user_message,
                document_ids=conversation.document_ids,
            )
        )

        logger.info(
            "Conversation response generated."
        )

        logger.debug(
            "Storing assistant response."
        )

        self.message_service.add_message(
            conversation=conversation,
            branch_id=branch.branch_id,
            role=MessageRole.ASSISTANT,
            content=response.response,
        )

        logger.debug(
            "Creating long-term memory."
        )

        user_message, assistant_message = (
            self.message_service.get_latest_interaction(
                conversation=conversation,
                branch_id=branch.branch_id,
            )
        )

        interaction_index = (
            self.message_service.get_interaction_count(
                conversation=conversation,
                branch_id=branch.branch_id,
            )
        )

        self.memory_service.process_interaction(
            conversation_id=conversation.conversation_id,
            branch_id=branch.branch_id,
            interaction_index=interaction_index,
            user_message=user_message,
            assistant_message=assistant_message,
        )

        logger.debug(
            "Persisting conversation."
        )

        self.store.update(
            conversation
        )

        logger.info(
            "Returning AI response."
        )

        return response
        
    
    def create_conversation(
        self,
        title: str | None = None,
    ) -> Conversation:
        """
        Creates a new conversation with its main branch.
        """

        logger.info(
            "Creating new conversation."
        )

        # Create conversation
        conversation = Conversation()

        # Override default title if provided
        if title:
            conversation.title = title

        # Create the main branch
        main_branch = self.branch_manager.create_main_branch(
            conversation
        )

        # Save conversation
        self.store.save(
            conversation
        )

        logger.info(
            f"Conversation created: {conversation.conversation_id}"
        )

        return conversation
    
    
    def get_conversation(
        self,
        conversation_id: UUID,
    ) -> Conversation:
        """
        Returns a conversation by its ID.
        """

        logger.info(
            f"Retrieving conversation: {conversation_id}"
        )

        conversation = self._get_conversation(
            conversation_id
        )

        logger.info(
            f"Conversation retrieved: {conversation_id}"
        )

        return conversation
    
    def delete_conversation(
        self,
        conversation_id: UUID,
    ) -> None:
        """
        Deletes a conversation and all
        associated memory.
        """

        logger.info(
            f"Deleting conversation: {conversation_id}"
        )

        # Validate conversation exists
        self._get_conversation(
            conversation_id,
        )

        # Delete conversation memories
        self.vector_store.delete_by_conversation_id(
            conversation_id=str(
                conversation_id,
            ),
            collection=(
                settings.MEMORY_COLLECTION_NAME
            ),
        )

        # Delete conversation
        self.store.delete(
            conversation_id,
        )

        logger.info(
            f"Conversation deleted: {conversation_id}"
        )
        
    def switch_branch(
        self,
        conversation_id: UUID,
        branch_id: UUID,
    ) -> Branch:
        """
        Switches the active branch of a conversation.
        """

        logger.info(
            f"Switching active branch '{branch_id}' "
            f"for conversation '{conversation_id}'."
        )

        # Retrieve conversation
        conversation = self._get_conversation(
            conversation_id
        )

        # Switch active branch
        active_branch = self.branch_manager.switch_branch(
            conversation,
            branch_id,
        )

        # Persist changes
        self.store.update(
            conversation
        )

        logger.info(
            f"Active branch switched to '{branch_id}' "
            f"for conversation '{conversation_id}'."
        )

        return active_branch
    
    def fork_branch(
        self,
        conversation_id: UUID,
        parent_branch_id: UUID,
        fork_message_id: UUID,
        name: str | None = None,
    ) -> Branch:
        """
        Creates a new branch from an existing branch.
        """

        logger.info(
            f"Forking branch '{parent_branch_id}' "
            f"at message '{fork_message_id}'."
        )

        # Retrieve conversation
        conversation = self._get_conversation(
            conversation_id
        )

        # Fork branch
        new_branch = self.branch_manager.fork_branch(
            conversation=conversation,
            parent_branch_id=parent_branch_id,
            fork_message_id=fork_message_id,
            name=name,
        )

        # Persist changes
        self.store.update(
            conversation
        )

        logger.info(
            f"Branch forked successfully: {new_branch.branch_id}"
        )

        return new_branch
    
    def get_all_conversations(
            self,
        ) -> list[Conversation]:
            """
            Returns all conversations.
            """

            logger.info(
                "Retrieving all conversations."
            )

            conversations = self.store.list_all()

            logger.info(
                f"{len(conversations)} conversations retrieved."
            )

            return conversations
        
    
    def get_branches(
        self,
        conversation_id: UUID,
    ) -> Conversation:
        """
        Returns a conversation containing all branches.
        """

        logger.info(
            f"Retrieving branches for conversation: {conversation_id}"
        )

        conversation = self._get_conversation(
            conversation_id
        )

        logger.info(
            f"{len(conversation.branches)} branches retrieved."
        )

        return conversation
    
    
    def delete_branch(
        self,
        conversation_id: UUID,
        branch_id: UUID,
    ) -> None:
        """
        Deletes a branch and all
        associated memory.
        """

        logger.info(
            f"Deleting branch: {branch_id}"
        )

        conversation = self._get_conversation(
            conversation_id
        )

        self.branch_manager.validate_delete(
            conversation,
            branch_id,
        )

        # Delete branch messages
        self.message_service.delete_branch_messages(
            conversation,
            branch_id,
        )

        # Delete branch memories
        self.vector_store.delete_by_branch_id(
            branch_id=str(
                branch_id,
            ),
            collection=(
                settings.MEMORY_COLLECTION_NAME
            ),
        )

        # Remove branch
        self.branch_manager.remove_branch(
            conversation,
            branch_id,
        )

        self.store.update(
            conversation,
        )

        logger.info(
            "Branch deleted successfully."
        )
        
        
    def associate_documents(
        self,
        conversation_id: UUID,
        document_ids: list[UUID],
    ) -> Conversation:
        """
        Associates one or more documents
        with a conversation.
        """

        logger.info(
            "Associating %d document(s) with conversation %s.",
            len(document_ids),
            conversation_id,
        )

        # Retrieve conversation
        conversation = self._get_conversation(
            conversation_id,
        )

        # Validate all documents exist
        for document_id in document_ids:

            document = (
                self.document_manager.get_document(
                    document_id,
                )
            )

            if document is None:

                raise EduVisionError(
                    f"Document not found: {document_id}",
                    status_code=404,
                )

            # Prevent duplicates
            if (
                document_id
                not in conversation.document_ids
            ):

                conversation.document_ids.append(
                    document_id,
                )

        # Persist changes
        self.store.update(
            conversation,
        )

        logger.info(
            "Conversation now references %d document(s).",
            len(
                conversation.document_ids,
            ),
        )

        return conversation
    
    
    def list_associated_documents(
        self,
        conversation_id: UUID,
    ) -> list[Document]:
        """
        Returns all documents
        associated with a conversation.
        """

        logger.info(
            "Retrieving associated documents for conversation: %s",
            conversation_id,
        )

        conversation = self._get_conversation(
            conversation_id,
        )

        documents = []

        for document_id in conversation.document_ids:

            document = (
                self.document_manager.get_document(
                    document_id,
                )
            )

            if document is not None:

                documents.append(
                    document,
                )

        logger.info(
            "%d associated document(s) retrieved.",
            len(
                documents,
            ),
        )

        return documents
    
    
    def remove_document_association(
        self,
        conversation_id: UUID,
        document_id: UUID,
    ) -> Conversation:
        """
        Removes a document association
        from a conversation.
        """

        logger.info(
            "Removing document %s from conversation %s.",
            document_id,
            conversation_id,
        )

        conversation = self._get_conversation(
            conversation_id,
        )

        if (
            document_id
            not in conversation.document_ids
        ):

            raise EduVisionError(
                "Document is not associated with this conversation.",
                status_code=404,
            )

        conversation.document_ids.remove(
            document_id,
        )

        self.store.update(
            conversation,
        )

        logger.info(
            "Document removed from conversation."
        )

        return conversation
    
    
    def get_query_for_message(
        self,
        conversation_id: UUID,
        message_id: UUID,
    ) -> str:
        """
        Returns the user query that
        produced the specified
        assistant message.
        """
        
        conversation = self._get_conversation(
            conversation_id,
        )

        assistant_message = (
            conversation.message_graph.get(
                message_id,
            )
        )

        if assistant_message is None:

            raise EduVisionError(
                "Message not found.",
                status_code=404,
            )

        if assistant_message.role != MessageRole.ASSISTANT:

            raise EduVisionError(
                "Message must be an assistant message.",
                status_code=400,
            )

        if assistant_message.parent_message_id is None:

            raise EduVisionError(
                "Assistant message has no parent user message.",
                status_code=400,
            )

        user_message = (
            conversation.message_graph.get(
                assistant_message.parent_message_id,
            )
        )

        if user_message is None:

            raise EduVisionError(
                "Parent user message not found.",
                status_code=404,
            )

        logger.info(
            "Recovered query '%s' for assistant message %s.",
            user_message.content,
            message_id,
        )
        return user_message.content