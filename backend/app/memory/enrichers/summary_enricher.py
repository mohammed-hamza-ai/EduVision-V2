from app.core.logger import (
    logger,
)
from app.infrastructure.llm.llm_gateway import (
    LLMGateway,
)
from app.memory.models.memory_record import (
    MemoryRecord,
)
from app.memory.prompts.memory_summary_prompt import (
    build_memory_summary_prompt,
)


class MemorySummaryEnricher:
    """
    Generates summaries for
    MemoryRecords.
    """

    def __init__(
        self,
    ) -> None:
        """
        Initializes the memory
        summary enricher.
        """

        self.llm_gateway = (
            LLMGateway()
        )

    def enrich(
        self,
        memory_records: list[MemoryRecord],
    ) -> list[MemoryRecord]:
        """
        Generates summaries for
        all MemoryRecords.
        """

        logger.info(
            "Generating memory summaries..."
        )

        for record in memory_records:

            prompt = (
                build_memory_summary_prompt(
                    memory=record.clean_memory,
                )
            )

            record.summary = (
                self.llm_gateway.generate_text(
                    prompt
                )
            )

        logger.info(
            "Memory summary generation completed."
        )

        return memory_records