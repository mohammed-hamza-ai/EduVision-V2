from datetime import UTC, datetime
from uuid import UUID
from app.core.exceptions import EduVisionError
from app.conversation.models.branch import Branch
from app.core.logger import logger
from app.conversation.models.conversation import Conversation
from app.conversation.models.message import Message, MessageRole
from app.core.constants import (
    MESSAGE_GRAPH_CORRUPTED_ERROR,
    BRANCH_NOT_FOUND_ERROR,
)


class MessageService:
    """
    Handles all message graph operations.
    """

    def _get_branch(
        self,
        conversation: Conversation,
        branch_id: UUID,
    ) -> Branch:
        """
        Retrieves a branch from a conversation.
        """

        branch = conversation.branches.get(branch_id)

        if branch is None:
            logger.error(
                f"Branch not found: {branch_id}"
            )
            raise EduVisionError(
                BRANCH_NOT_FOUND_ERROR,
                status_code=404,
            )

        return branch


    def add_message(
        self,
        conversation: Conversation,
        branch_id: UUID,
        role: MessageRole,
        content: str,
    ) -> Message:
        """
        Creates a new message, appends it to the message graph,
        updates the branch head, and returns the created message.
        """

        logger.info(f"Adding message to branch: {branch_id}.")

        # Validate graph consistency
        self._validate_branch_state(
            conversation,
            branch_id
        )

        # Retrieve branch
        branch = self._get_branch(
            conversation,
            branch_id
        )

        # Determine parent message
        parent_message_id = branch.head_message_id

        # Create message
        message = Message(
            branch_id=branch_id,
            parent_message_id=parent_message_id,
            role=role,
            content=content,
        )

        # Store message
        conversation.message_graph[
            message.message_id
        ] = message

        logger.debug(
            "Message appended to message graph."
        )
        
        logger.info(
            f"Message created: {message.message_id}"
        )

        # Update branch head
        self._update_branch_head(
            conversation,
            branch_id,
            message.message_id
        )

        # Update conversation timestamp
        conversation.updated_at = datetime.now(UTC)

        logger.debug(
            "Conversation timestamp updated."
        )

        logger.info(
            "Message successfully added."
        )

        return message
    
    
    def _validate_branch_state(
        self,
        conversation: Conversation,
        branch_id: UUID,
    ) -> Branch:
        """
        Validates that a branch is in a valid state to accept a new message.
        """

        logger.debug(
            f"Validating branch state: {branch_id}"
        )

        # Retrieve branch (also validates existence)
        branch = self._get_branch(
            conversation,
            branch_id,
        )

        # Empty branch (first message)
        if branch.head_message_id is None:
            logger.debug(
                "Branch is empty. Ready for first message."
            )
            return

        # Validate head message exists
        if branch.head_message_id not in conversation.message_graph:
            logger.error(
                "Branch head not found in message graph."
            )
            raise EduVisionError(
                MESSAGE_GRAPH_CORRUPTED_ERROR,
                status_code=400,
            )

        logger.debug(
            "Branch state validation successful."
        )
            
    
    def _update_branch_head(
        self,
        conversation: Conversation,
        branch_id: UUID,
        message_id: UUID,
    ) -> None:
        """
        Updates the head message of a branch.
        """

        logger.debug(
            f"Updating head of branch: {branch_id}"
        )

        branch = self._get_branch(
            conversation,
            branch_id,
        )

        branch.head_message_id = message_id
        branch.updated_at = datetime.now(UTC)

        logger.debug(
            f"Branch head updated to message: {message_id}"
        )
        
        
    def _traverse_message_graph(
        self,
        conversation: Conversation,
        head_message_id: UUID | None,
    ) -> list[Message]:
        """
        Traverses the message graph starting from the head message
        and returns the messages in reverse chronological order.
        """

        logger.debug(
            f"Traversing message graph from head: {head_message_id}"
        )

        history: list[Message] = []

        current_message_id = head_message_id

        while current_message_id is not None:

            message = conversation.message_graph.get(
                current_message_id
            )

            if message is None:
                logger.error(
                    f"Message not found during traversal: {current_message_id}"
                )
                raise EduVisionError(
                    MESSAGE_GRAPH_CORRUPTED_ERROR,
                    status_code=400,
                )
                            
            history.append(message)

            current_message_id = message.parent_message_id

        logger.debug(
            f"Traversal completed. Messages traversed: {len(history)}"
        )

        return history
    
    
    def get_branch_history(
        self,
        conversation: Conversation,
        branch_id: UUID,
    ) -> list[Message]:
        """
        Returns the complete message history of a branch
        in chronological order.
        """

        logger.info(
            f"Retrieving history for branch: {branch_id}"
        )

        # Validate branch state
        self._validate_branch_state(
            conversation,
            branch_id,
        )

        # Retrieve branch
        branch = self._get_branch(
            conversation,
            branch_id,
        )

        # Traverse message graph
        history = self._traverse_message_graph(
            conversation,
            branch.head_message_id,
        )

        logger.debug(
            "Converting history to chronological order."
        )
        
        # Convert to chronological order
        history.reverse()

        logger.info(
            f"Retrieved {len(history)} messages."
        )

        return history
    
    
    def delete_branch_messages(
        self,
        conversation: Conversation,
        branch_id: UUID,
        ) -> None:
        """
        Deletes all messages belonging to a branch.
        """

        logger.info(
            f"Deleting messages for branch: {branch_id}"
        )

        messages_to_delete = [
            message_id
            for message_id, message in conversation.message_graph.items()
            if message.branch_id == branch_id
        ]

        for message_id in messages_to_delete:
            del conversation.message_graph[message_id]

        logger.info(
            f"Deleted {len(messages_to_delete)} messages."
        )
        
    
    def get_latest_interaction(
        self,
        conversation: Conversation,
        branch_id: UUID,
    ) -> tuple[Message, Message]:
        """
        Returns the latest completed
        user-assistant interaction.
        """

        history = self.get_branch_history(
            conversation,
            branch_id,
        )

        if len(
            history
        ) < 2:

            raise ValueError(
                "Not enough messages to "
                "build an interaction."
            )

        user_message = history[-2]
        assistant_message = history[-1]

        if (
            user_message.role
            != MessageRole.USER
        ):

            raise ValueError(
                "Latest interaction does "
                "not begin with a user "
                "message."
            )

        if (
            assistant_message.role
            != MessageRole.ASSISTANT
        ):

            raise ValueError(
                "Latest interaction does "
                "not end with an assistant "
                "message."
            )

        return (
            user_message,
            assistant_message,
        )
        
        
    def get_interaction_count(
        self,
        conversation: Conversation,
        branch_id: UUID,
    ) -> int:
        """
        Returns the number of completed
        user-assistant interactions.
        """

        history = self.get_branch_history(
            conversation,
            branch_id,
        )

        return len(history) // 2


    def get_branch_interaction_ranges(
        self,
        conversation: Conversation,
        branch_id: UUID,
    ) -> list[dict[str, UUID | int]]:
        """
        Returns the interaction index ranges for each
        branch represented in the active branch history.
        """

        history = self.get_branch_history(
            conversation,
            branch_id,
        )

        if len(history) % 2 != 0:
            raise EduVisionError(
                MESSAGE_GRAPH_CORRUPTED_ERROR,
                status_code=400,
            )

        ranges: list[dict[str, UUID | int]] = []

        for index in range(0, len(history), 2):

            user_message = history[index]
            assistant_message = history[index + 1]

            # Validate interaction structure
            if (
                user_message.role != MessageRole.USER
                or assistant_message.role != MessageRole.ASSISTANT
                or user_message.branch_id != assistant_message.branch_id
            ):
                raise EduVisionError(
                    MESSAGE_GRAPH_CORRUPTED_ERROR,
                    status_code=400,
                )

            current_branch_id = user_message.branch_id
            interaction_index = (index // 2) + 1

            # Extend the previous range if it belongs
            # to the same originating branch.
            if (
                ranges
                and ranges[-1]["branch_id"] == current_branch_id
            ):
                ranges[-1]["end"] = interaction_index

            else:
                ranges.append(
                    {
                        "branch_id": current_branch_id,
                        "start": interaction_index,
                        "end": interaction_index,
                    }
                )

        return ranges