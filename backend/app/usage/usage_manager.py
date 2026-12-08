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
                SELECT gemini_requests, youtube_searches, pdf_uploads, pdf_uploads_in_progress
                FROM user_usage
                WHERE user_id = ?
                """,
                (str(user_id),),
            ).fetchone()

        if row is None:
            return {
                "gemini_requests": 0,
                "youtube_searches": 0,
                "pdf_uploads": 0,
                "pdf_uploads_in_progess": 0,
            }

        return dict(row)

    
    def begin_pdf_upload(self, user_id: UUID) -> bool:
        with database.connect() as connection:
            connection.execute("BEGIN IMMEDIATE")

            user = connection.execute(
                "SELECT email FROM users WHERE user_id = ?",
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
                """
                SELECT pdf_uploads, pdf_uploads_in_progress
                FROM user_usage
                WHERE user_id = ?
                """,
                (str(user_id),),
            ).fetchone()

            if (
                usage["pdf_uploads"]
                + usage["pdf_uploads_in_progress"]
                >= settings.PDF_USER_LIMIT
            ):
                logger.warning(
                    "PDF upload limit reached for user %s",
                    user_id,
                )
                return False

            connection.execute(
                """
                UPDATE user_usage
                SET pdf_uploads_in_progress =
                    pdf_uploads_in_progress + 1
                WHERE user_id = ?
                """,
                (str(user_id),),
            )

        logger.info("PDF upload reserved for user %s", user_id)
        return True


    def complete_pdf_upload(self, user_id: UUID) -> None:
        with database.connect() as connection:
            connection.execute("BEGIN IMMEDIATE")

            user = connection.execute(
                "SELECT email FROM users WHERE user_id = ?",
                (str(user_id),),
            ).fetchone()

            if user is None:
                raise ValueError("User not found.")

            if is_admin(user["email"]):
                return

            connection.execute(
                """
                UPDATE user_usage
                SET
                    pdf_uploads = pdf_uploads + 1,
                    pdf_uploads_in_progress =
                        MAX(pdf_uploads_in_progress - 1, 0)
                WHERE user_id = ?
                """,
                (str(user_id),),
            )

        logger.info("PDF upload completed for user %s", user_id)


    def cancel_pdf_upload(self, user_id: UUID) -> None:
        with database.connect() as connection:
            connection.execute("BEGIN IMMEDIATE")

            user = connection.execute(
                "SELECT email FROM users WHERE user_id = ?",
                (str(user_id),),
            ).fetchone()

            if user is None:
                raise ValueError("User not found.")

            if is_admin(user["email"]):
                return

            connection.execute(
                """
                UPDATE user_usage
                SET pdf_uploads_in_progress =
                    MAX(pdf_uploads_in_progress - 1, 0)
                WHERE user_id = ?
                """,
                (str(user_id),),
            )

        logger.info("PDF upload cancelled for user %s", user_id)


usage_manager = UsageManager()