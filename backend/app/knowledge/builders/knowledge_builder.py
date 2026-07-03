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
from app.knowledge.enrichers.summary_enricher import SummaryEnricher
from app.knowledge.enrichers.keyword_enricher import KeywordEnricher
from app.knowledge.embedders.knowledge_embedder import (
    KnowledgeEmbedder,
)
from app.knowledge.vector_indexer import (
    VectorIndexer,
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
    
        self.chunk_builder = ChunkBuilder()  
        
        self.summary_enricher = SummaryEnricher()
        
        self.keyword_enricher = KeywordEnricher()
        
        self.record_builder = KnowledgeRecordBuilder()
            
        self.knowledge_embedder = KnowledgeEmbedder()
            
        self.vector_indexer = VectorIndexer()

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
            
            records = self.summary_enricher.enrich(
                records,
            )
            
            records = self.keyword_enricher.enrich(
                records,                                
            )
            
            records = (
                self.knowledge_embedder.embed(
                    records
                )
            )
            
            records = (
                self.vector_indexer.index(
                    records
                )
            )
            
            return records