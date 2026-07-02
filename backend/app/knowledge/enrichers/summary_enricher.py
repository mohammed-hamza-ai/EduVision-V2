from app.core.logger import logger
from app.infrastructure.llm.llm_gateway import (
    LLMGateway,
)
from app.knowledge.models.knowledge_record import (
    KnowledgeRecord,
)
from app.knowledge.prompts.summary_prompt import (
    build_summary_prompt,
)


class SummaryEnricher:
    """
    Generates summaries for KnowledgeRecords.
    """

    MIN_SUMMARIZATION_WORDS = 20

    def __init__(
        self,
    ) -> None:
        """
        Initializes the summary enricher.
        """

        self.llm_gateway = (
            LLMGateway()
        )

    def enrich(
        self,
        knowledge_records: list[KnowledgeRecord],
    ) -> list[KnowledgeRecord]:
        """
        Generates summaries for all
        KnowledgeRecords.
        """

        logger.info(
            "Generating summaries..."
        )

        for record in knowledge_records:

            # Skip LLM for very small chunks
            if (
                len(
                    record.clean_text.split()
                )
                < self.MIN_SUMMARIZATION_WORDS
            ):
                record.summary = (
                    record.clean_text
                )
                continue

            prompt = (
                build_summary_prompt(
                    record.clean_text
                )
            )

            record.summary = (
                self.llm_gateway.generate_text(
                    prompt
                )
            )

        logger.info(
            "Summary generation completed."
        )

        return knowledge_records