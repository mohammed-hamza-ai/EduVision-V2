from app.knowledge.processors.text_cleaner import (
    TextCleaner,
)
from app.knowledge.models.document import Document
from app.knowledge.models.knowledge_record import (
    KnowledgeRecord,
)
from app.knowledge.schemas.section import Section
from app.core.logger import logger


class KnowledgeRecordBuilder:
    """
    Builds KnowledgeRecords from document sections.
    """

    def __init__(
        self,
    ) -> None:
        """
        Initializes the KnowledgeRecordBuilder.
        """

        self.text_cleaner = TextCleaner()

    def build(
        self,
        document: Document,
        sections: list[Section],
    ) -> list[KnowledgeRecord]:
        """
        Converts Sections into KnowledgeRecords.
        """

        records: list[KnowledgeRecord] = []

        for section in sections:

            records.append(
                KnowledgeRecord(
                    document_id=document.document_id,
                    filename=document.filename,
                    source_type=section.source_type,
                    source_number=section.source_number,
                    raw_text=section.text,
                    clean_text=self.text_cleaner.clean(
                        section.text
                    ),
                    chunk_index=section.chunk_index,
                    images=section.images,
                    metadata=document.metadata,
                )
            )
        logger.info(
            f"Knowledge records created: "
            f"{len(records)}"
        )

        return records