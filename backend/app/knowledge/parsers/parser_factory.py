from pathlib import Path

from app.core.constants import (
    UNSUPPORTED_DOCUMENT_TYPE_ERROR,
)
from app.core.exceptions import EduVisionError
from app.knowledge.parsers.base_parser import BaseParser
from app.knowledge.parsers.pdf_parser import PDFParser
from app.knowledge.parsers.docx_parser import DOCXParser


class ParserFactory:
    """
    Factory responsible for returning the appropriate
    document parser based on file type.
    """

    @staticmethod
    def get_parser(
        file_path: str,
    ) -> BaseParser:
        """
        Returns the appropriate parser for a document.
        """

        extension = (
            Path(file_path)
            .suffix
            .lower()
        )

        match extension:

            case ".pdf":
                return PDFParser()
            
            case ".docx":
                return DOCXParser()

            case _:
                raise EduVisionError(
                    UNSUPPORTED_DOCUMENT_TYPE_ERROR,
                    status_code=400,
                )