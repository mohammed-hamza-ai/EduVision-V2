from venv import logger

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
from app.knowledge.builders.chunk_builder import (
    ChunkBuilder,
)
from app.core.logger import logger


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
    
        self.chunk_builder = ChunkBuilder()  
        
        self.record_builder = (
            KnowledgeRecordBuilder()
        )

    def build(
    self,
    document: Document,
    ) -> list[KnowledgeRecord]:

            logger.info(
            "Extracting document sections..."
            )
        
            sections = self.section_extractor.extract(
                document
            )

            
            logger.info(
                "Mapping images to sections..."
            )
            sections = self.image_mapper.map(
                document,
                sections,
            )

            logger.info(
            "Chunking document..."
            )
            sections = self.chunk_builder.build(      # <- Must be called
                sections
            )

            
            logger.info(
                "Building knowledge records..."
            )
            records = self.record_builder.build(
                document,
                sections,
            )

            return records