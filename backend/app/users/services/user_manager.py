from uuid import UUID

from app.core.logger import (
    logger,
)
from app.infrastructure.database.database import (
    database,
)
from app.users.models.user import (
    User,
)


class UserManager:
    """
    Manages persistent EduVision
    users.
    """

    def create_user(
        self,
        user: User,
    ) -> User:

        logger.info(
            "Creating user: %s",
            user.user_id,
        )

        with database.connect() as connection:

            connection.execute(
                """
                INSERT INTO users (
                    user_id,
                    name,
                    email,
                    created_at
                )
                VALUES (?, ?, ?, ?)
                """,
                (
                    str(user.user_id),
                    user.name,
                    user.email,
                    user.created_at.isoformat(),
                ),
            )

        logger.info(
            "User created: %s",
            user.user_id,
        )

        return user

    def get_user(
        self,
        user_id: UUID,
    ) -> User | None:

        logger.info(
            "Retrieving user: %s",
            user_id,
        )

        with database.connect() as connection:

            row = connection.execute(
                """
                SELECT *
                FROM users
                WHERE user_id = ?
                """,
                (
                    str(user_id),
                ),
            ).fetchone()

        if row is None:

            logger.warning(
                "User not found: %s",
                user_id,
            )

            return None

        user = User(
            user_id=UUID(row["user_id"]),
            name=row["name"],
            email=row["email"],
            created_at=row["created_at"],
        )

        logger.info(
            "User retrieved: %s",
            user_id,
        )

        return user

    def get_user_by_email(
        self,
        email: str,
    ) -> User | None:

        with database.connect() as connection:

            row = connection.execute(
                """
                SELECT *
                FROM users
                WHERE email = ?
                """,
                (
                    email,
                ),
            ).fetchone()

        if row is None:
            return None

        return User(
            user_id=UUID(row["user_id"]),
            name=row["name"],
            email=row["email"],
            created_at=row["created_at"],
        )

    def delete_user(
        self,
        user_id: UUID,
    ) -> bool:

        logger.info(
            "Deleting user: %s",
            user_id,
        )

        with database.connect() as connection:

            cursor = connection.execute(
                """
                DELETE FROM users
                WHERE user_id = ?
                """,
                (
                    str(user_id),
                ),
            )

        if cursor.rowcount == 0:

            logger.warning(
                "User not found: %s",
                user_id,
            )

            return False

        logger.info(
            "User deleted: %s",
            user_id,
        )

        return True