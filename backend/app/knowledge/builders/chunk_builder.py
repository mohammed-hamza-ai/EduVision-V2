from app.knowledge.chunkers.paragraph_chunker import (
    ParagraphChunker,
)
from app.knowledge.schemas.section import Section
from app.core.logger import logger


class ChunkBuilder:
    """
    Splits page-level Sections into
    paragraph-level Sections.
    """

    def __init__(
        self,
    ) -> None:

        self.paragraph_chunker = (
            ParagraphChunker()
        )

    def build(
        self,
        sections: list[Section],
    ) -> list[Section]:
        """
        Converts page-level Sections into
        paragraph-level Sections.
        """

        chunked_sections: list[Section] = []

        for section in sections:

            chunked_sections.extend(
                self.paragraph_chunker.chunk(
                    section
                )
            )
            
        logger.info(
                f"Chunking completed: "
                f"{len(chunked_sections)} chunks generated."
            )
        
        return chunked_sections