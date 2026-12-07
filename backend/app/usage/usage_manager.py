from uuid import UUID

from app.core.logger import logger
from app.core.config import settings
from app.infrastructure.database.database import database
from app.auth.utils.admin import is_admin


class UsageManager:
    """
    Manages lifetime API usage limits
    for EduVision users.
    """

    SERVICE_LIMITS = {
        "gemini": (
            "gemini_requests",
            settings.GEMINI_USER_LIMIT,
        ),
        "youtube": (
            "youtube_searches",
            settings.YOUTUBE_USER_LIMIT,
        ),
    }

    def reserve_usage(
        self,
        user_id: UUID,
        service: str,
    ) -> bool:

        if service not in self.SERVICE_LIMITS:
            raise ValueError(
                f"Unsupported service: {service}"
            )

        column, limit = self.SERVICE_LIMITS[service]

        with database.connect() as connection:

            connection.execute("BEGIN IMMEDIATE")

            user = connection.execute(
                """
                SELECT email
                FROM users
                WHERE user_id = ?
                """,
                (str(user_id),),
            ).fetchone()

            if user is None:
                raise ValueError("User not found.")

            if is_admin(user["email"]):
                return True

            connection.execute(
                """
                INSERT OR IGNORE INTO user_usage (user_id)
                VALUES (?)
                """,
                (str(user_id),),
            )

            usage = connection.execute(
                f"""
                SELECT {column}
                FROM user_usage
                WHERE user_id = ?
                """,
                (str(user_id),),
            ).fetchone()

            if usage[column] >= limit:
                logger.warning(
                    "%s usage limit reached for user %s",
                    service,
                    user_id,
                )
                return False

            connection.execute(
                f"""
                UPDATE user_usage
                SET {column} = {column} + 1
                WHERE user_id = ?
                """,
                (str(user_id),),
            )

            check = connection.execute(
                """
                SELECT * FROM user_usage
                WHERE user_id = ?
                """,
                (str(user_id),),
            ).fetchone()

            print("DEBUG AFTER UPDATE:", dict(check))

        logger.info(
            "%s usage reserved for user %s",
            service,
            user_id,
        )

        return True

    def refund_usage(
        self,
        user_id: UUID,
        service: str,
    ) -> None:

        if service not in self.SERVICE_LIMITS:
            raise ValueError(
                f"Unsupported service: {service}"
            )

        column, _ = self.SERVICE_LIMITS[service]

        with database.connect() as connection:

            connection.execute("BEGIN IMMEDIATE")

            connection.execute(
                f"""
                UPDATE user_usage
                SET {column} = MAX({column} - 1, 0)
                WHERE user_id = ?
                """,
                (str(user_id),),
            )

        logger.info(
            "%s usage refunded for user %s",
            service,
            user_id,
        )

    def get_usage(
        self,
        user_id: UUID,
    ) -> dict:

        with database.connect() as connection:

            row = connection.execute(
                """
                SELECT gemini_requests, youtube_searches
                FROM user_usage
                WHERE user_id = ?
                """,
                (str(user_id),),
            ).fetchone()

        if row is None:
            return {
                "gemini_requests": 0,
                "youtube_searches": 0,
            }

        return dict(row)


usage_manager = UsageManager()