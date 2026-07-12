from abc import ABC, abstractmethod
from uuid import UUID

from app.knowledge.models.document import (
    Document,
)


class BaseParser(ABC):
    """
    Base class for all document parsers.

    Every parser converts an uploaded
    document into the canonical Document
    representation used throughout the
    knowledge pipeline.
    """

    @abstractmethod
    def parse(
        self,
        file_path: str,
        document_id: UUID,
        user_id: UUID,
    ) -> Document:
        """
        Parses a document and returns
        a Document object.
        """

        pass