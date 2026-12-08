import sqlite3
from pathlib import Path


DATABASE_PATH = Path(
    "data/eduvision.db"
)


class Database:
    """
    Manages the EduVision SQLite
    database connection.
    """

    def __init__(
        self,
    ) -> None:

        DATABASE_PATH.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        self.database_path = (
            DATABASE_PATH
        )

        self.initialize()

    def connect(
        self,
    ) -> sqlite3.Connection:

        connection = sqlite3.connect(
            self.database_path,
        )

        connection.row_factory = (
            sqlite3.Row
        )

        connection.execute("PRAGMA foreign_keys = ON")

        return connection

    def initialize(
        self,
    ) -> None:

        with self.connect() as connection:

            connection.execute(
                """
                CREATE TABLE IF NOT EXISTS users (
                    user_id TEXT PRIMARY KEY,
                    name TEXT NOT NULL,
                    email TEXT NOT NULL UNIQUE,
                    created_at TEXT NOT NULL
                )
                """
            )

            connection.execute(
                """
                CREATE TABLE IF NOT EXISTS conversations (
                    conversation_id TEXT PRIMARY KEY,
                    user_id TEXT NOT NULL,
                    data TEXT NOT NULL
                )
                """
            )

            connection.execute(
                """
                CREATE INDEX IF NOT EXISTS
                idx_conversations_user_id
                ON conversations (user_id)
                """
            )

            connection.execute(
                """
                CREATE TABLE IF NOT EXISTS documents (
                    document_id TEXT PRIMARY KEY,
                    user_id TEXT NOT NULL,
                    filename TEXT NOT NULL,
                    data TEXT NOT NULL
                )
                """
            )

            connection.execute(
                """
                CREATE INDEX IF NOT EXISTS
                idx_documents_user_id
                ON documents (user_id)
                """
            )

            connection.execute(
                """
                CREATE TABLE IF NOT EXISTS user_usage (
                    user_id TEXT PRIMARY KEY,
                    gemini_requests INTEGER NOT NULL DEFAULT 0,
                    youtube_searches INTEGER NOT NULL DEFAULT 0,
                    pdf_uploads INTEGER NOT NULL DEFAULT 0,
                    pdf_uploads_in_progress INTEGER NOT NULL DEFAULT 0,
                    FOREIGN KEY (user_id)
                        REFERENCES users (user_id)
                        ON DELETE CASCADE
                )
                """
            )

            # Add missing columns to existing databases
            columns = {
                row[1]
                for row in connection.execute(
                    "PRAGMA table_info(user_usage)"
                ).fetchall()
            }

            if "pdf_uploads" not in columns:
                connection.execute(
                    """
                    ALTER TABLE user_usage
                    ADD COLUMN pdf_uploads INTEGER NOT NULL DEFAULT 0
                    """
                )

            if "pdf_uploads_in_progress" not in columns:
                connection.execute(
                    """
                    ALTER TABLE user_usage
                    ADD COLUMN pdf_uploads_in_progress INTEGER NOT NULL DEFAULT 0
                    """
                )


database = Database()