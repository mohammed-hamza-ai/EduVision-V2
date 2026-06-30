from email import message
from uuid import UUID
from app.core.constants import(
    BRANCH_NOT_FOUND_ERROR,
    MESSAGE_NOT_FOUND_ERROR,
    MAIN_BRANCH_DELETE_ERROR,
    ACTIVE_BRANCH_DELETE_ERROR,
)
from app.core.logger import logger
from app.conversation.models.branch import Branch
from app.conversation.models.conversation import Conversation
from datetime import UTC, datetime
from app.core.exceptions import EduVisionError

class BranchManager:
    """
    Handles all branch-related operations within a conversation.
    """
    
    def _get_branch(
        self,
        conversation: Conversation,
        branch_id: UUID,
        ) -> Branch:
        """
        Retrieves a branch from a conversation.
        """

        branch = conversation.branches.get(
            branch_id
        )

        if branch is None:
            logger.error(
                f"Branch not found: {branch_id}"
            )
            raise EduVisionError(
                BRANCH_NOT_FOUND_ERROR,
                status_code=404,
            )

        return branch
    
             
    def _set_active_branch(
        self,
        conversation: Conversation,
        branch_id: UUID,
    ) -> None:
        """
        Sets the active branch.
        """
        logger.debug(
        f"Setting active branch: {branch_id}"
        )

        # Validate branch exists
        self._get_branch(
            conversation,
            branch_id,
        )

        conversation.active_branch_id = branch_id
        conversation.updated_at = datetime.now(UTC)

        logger.info(
            f"Active branch set to: {branch_id}"
        )
        
        
    def _generate_branch_name(
        self,
        conversation: Conversation,
    ) -> str:
        """
        Generates a default branch name.
        """

        logger.debug(
            "Generating default branch name."
        )

        branch_number = len(conversation.branches)

        return f"Branch {branch_number}"
            
    
        # ---------- Public API ----------

    def create_main_branch(
        self,
        conversation: Conversation,
    ) -> Branch:
        """
        Creates the root branch for a conversation.
        """

        logger.info("Creating main branch.")

        branch = Branch(
            conversation_id=conversation.conversation_id,
            name="Main",
        )

        # Register the branch
        conversation.branches[branch.branch_id] = branch

        # Make it the active branch
        self._set_active_branch(
            conversation,
            branch.branch_id,
        )

        logger.info(
            f"Main branch created: {branch.branch_id}"
        )

        return branch

    
    def get_active_branch(
        self,
        conversation: Conversation,
        ) -> Branch:
        """
        Returns the currently active branch.
        """

        logger.debug(
            "Retrieving active branch."
        )

        branch = self._get_branch(
            conversation,
            conversation.active_branch_id,
        )

        logger.debug(
            f"Active branch: {branch.branch_id}"
        )

        return branch
        
    def switch_branch(
    self,
    conversation: Conversation,
    branch_id: UUID,
    ) -> Branch:
        """
        Switches the active branch.
        """

        logger.info(
            f"Switching to branch: {branch_id}"
        )

        # Validate and retrieve branch
        branch = self._get_branch(
            conversation,
            branch_id,
        )

        # Update active branch
        self._set_active_branch(
            conversation,
            branch_id,
        )

        logger.info(
            f"Active branch switched to: {branch.branch_id}"
        )

        return branch
        
        
    def fork_branch(
        self,
        conversation: Conversation,
        parent_branch_id: UUID,
        fork_message_id: UUID,
        name: str | None = None,
        ) -> Branch:
        """
        Creates a new branch from an existing branch.
        """
        
        if fork_message_id not in conversation.message_graph:
            logger.error(
                f"Fork message not found: {fork_message_id}"
            )
            raise EduVisionError(
                MESSAGE_NOT_FOUND_ERROR,
                status_code=404,
            )
            
        # Validate parent branch
        parent_branch = self._get_branch(
            conversation,
            parent_branch_id,
        )

        # Retrieve fork message
        fork_message = conversation.message_graph[
            fork_message_id
        ]

        # Ensure the message belongs to the parent branch
        if fork_message.branch_id != parent_branch.branch_id:
            logger.error(
                "Fork message does not belong to the parent branch."
            )
            raise EduVisionError(
                MESSAGE_NOT_FOUND_ERROR,
                status_code=400,
                )
            
        # Generate default name
        if name is None:
            name = self._generate_branch_name(
                conversation
            )
        
        logger.debug(
            "Creating forked branch."
        )   
        
        branch = Branch(
            conversation_id=conversation.conversation_id,
            parent_branch_id=parent_branch.branch_id,
            fork_message_id=fork_message_id,
            head_message_id=fork_message_id,
            name=name,
        )
        
        conversation.branches[
            branch.branch_id
        ] = branch
        
        self._set_active_branch(
            conversation,
            branch.branch_id,
        )
                
        logger.info(
            f"Branch created: {branch.branch_id}"
        )
        
        logger.info(
            f"Active branch switched to: {branch.branch_id}"
        )
        
        return branch
    
    
    def validate_delete(
        self,
        conversation: Conversation,
        branch_id: UUID,
        ) -> None:

        branch = self._get_branch(
            conversation,
            branch_id,
        )

        if branch.parent_branch_id is None:
            raise EduVisionError(
                MAIN_BRANCH_DELETE_ERROR,
                400,
            )

        if conversation.active_branch_id == branch_id:
            raise EduVisionError(
                ACTIVE_BRANCH_DELETE_ERROR,
                400,
            )
            
    
    def remove_branch(
        self,
        conversation: Conversation,
        branch_id: UUID,
        ) -> None:

        logger.info(
            f"Removing branch: {branch_id}"
        )

        conversation.branches.pop(
            branch_id
        )

        conversation.updated_at = datetime.now(UTC)

        logger.info(
            "Branch removed successfully."
        )