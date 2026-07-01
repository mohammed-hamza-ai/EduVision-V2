from pathlib import Path
from uuid import uuid4

from app.core.constants import (
    UNSUPPORTED_DOCUMENT_TYPE_ERROR,
)
from app.core.exceptions import EduVisionError
from app.core.logger import logger
from app.knowledge.models.document import Document
from app.knowledge.parsers.parser_factory import (
    ParserFactory,
)


class DocumentManager:
    """
    Handles document ingestion.

    Responsibilities:
    - Validate uploaded documents.
    - Generate document IDs.
    - Select the appropriate parser.
    - Return the parsed Document.
    """

    SUPPORTED_EXTENSIONS = {
        ".pdf",
        ".docx",
        ".pptx",
        ".epub",
    }

    def ingest_document(
        self,
        file_path: str,
    ) -> Document:
        """
        Ingests a document and returns its canonical representation.
        """

        logger.info(
            f"Ingesting document: {file_path}"
        )

        self._validate_document(
            file_path
        )

        document_id = uuid4()

        parser = (
            ParserFactory.get_parser(
                file_path
            )
        )

        document = parser.parse(
            file_path=file_path,
            document_id=document_id,
        )

        logger.info(
            f"Document successfully parsed: "
            f"{document.document_id}"
        )

        return document


    def _validate_document(
        self,
        file_path: str,
    ) -> None:
        """
        Validates a document before parsing.
        """

        path = Path(file_path)

        if not path.exists():

            logger.error(
                "Document not found."
            )

            raise EduVisionError(
                "Document not found.",
                status_code=404,
            )

        extension = (
            path.suffix.lower()
        )

        if (
            extension
            not in self.SUPPORTED_EXTENSIONS
        ):

            logger.error(
                f"Unsupported document type: "
                f"{extension}"
            )

            raise EduVisionError(
                UNSUPPORTED_DOCUMENT_TYPE_ERROR,
                status_code=400,
            )