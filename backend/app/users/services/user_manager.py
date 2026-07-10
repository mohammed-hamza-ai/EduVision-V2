from uuid import UUID

from app.core.logger import (
    logger,
)
from app.users.models.user import (
    User,
)


class UserManager:
    """
    Manages EduVision users.
    """

    def __init__(
        self,
    ) -> None:
        """
        Initializes the user
        manager.
        """

        self.users: dict[
            UUID,
            User,
        ] = {}

    def create_user(
        self,
        user: User,
    ) -> User:
        """
        Creates a new user.
        """

        logger.info(
            "Creating user: %s",
            user.user_id,
        )

        self.users[
            user.user_id
        ] = user

        logger.info(
            "User created: %s",
            user.user_id,
        )

        return user

    def get_user(
        self,
        user_id: UUID,
    ) -> User | None:
        """
        Retrieves a user by ID.
        """

        logger.info(
            "Retrieving user: %s",
            user_id,
        )

        user = self.users.get(
            user_id,
        )

        if user is None:

            logger.warning(
                "User not found: %s",
                user_id,
            )

            return None

        logger.info(
            "User retrieved: %s",
            user_id,
        )

        return user

    def delete_user(
        self,
        user_id: UUID,
    ) -> bool:
        """
        Deletes a user.
        """

        logger.info(
            "Deleting user: %s",
            user_id,
        )

        if (
            user_id
            not in self.users
        ):

            logger.warning(
                "User not found: %s",
                user_id,
            )

            return False

        del self.users[
            user_id
        ]

        logger.info(
            "User deleted: %s",
            user_id,
        )

        return True
    
    
    def get_user_by_email(
        self,
        email: str,
    ) -> User | None:
        """
        Retrieves a user by
        email address.
        """

        for user in (
            self.users.values()
        ):

            if (
                user.email
                == email
            ):

                return user

        return None