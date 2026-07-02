from app.knowledge.builders.knowledge_record_builder import (
    KnowledgeRecordBuilder,
)
from app.knowledge.extractors.image_mapper import (
    ImageMapper,
)
from app.knowledge.extractors.section_extractor import (
    SectionExtractor,
)
from app.knowledge.models.document import Document
from app.knowledge.models.knowledge_record import (
    KnowledgeRecord,
)


class KnowledgeBuilder:
    """
    Orchestrates the creation of KnowledgeRecords
    from a parsed Document.
    """

    def __init__(
        self,
    ) -> None:
        """
        Initializes pipeline components.
        """

        self.section_extractor = (
            SectionExtractor()
        )

        self.image_mapper = (
            ImageMapper()
        )

        self.record_builder = (
            KnowledgeRecordBuilder()
        )

    def build(
        self,
        document: Document,
    ) -> list[KnowledgeRecord]:
        """
        Converts a Document into KnowledgeRecords.
        """

        # Extract logical sections
        sections = (
            self.section_extractor.extract(
                document
            )
        )

        # Associate images
        sections = (
            self.image_mapper.map(
                document,
                sections,
            )
        )

        # Build KnowledgeRecords
        records = (
            self.record_builder.build(
                document,
                sections,
            )
        )

        return records