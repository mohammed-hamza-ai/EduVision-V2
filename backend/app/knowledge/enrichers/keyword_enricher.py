import json

from app.core.logger import logger
from app.infrastructure.llm.llm_gateway import (
    LLMGateway,
)
from app.knowledge.models.knowledge_record import (
    KnowledgeRecord,
)
from app.knowledge.prompts.keyword_prompt import (
    build_keyword_prompt,
)


class KeywordEnricher:
    """
    Generates keywords for KnowledgeRecords.
    """

    def __init__(
        self,
    ) -> None:
        """
        Initializes the keyword enricher.
        """

        self.llm_gateway = (
            LLMGateway()
        )
        
        
    def enrich(
        self,
        knowledge_records: list[KnowledgeRecord],
    ) -> list[KnowledgeRecord]:
        """
        Generates keywords for all
        KnowledgeRecords.
        """

        logger.info(
            "Extracting keywords..."
        )

        for record in knowledge_records:

            prompt = (
                build_keyword_prompt(
                    summary=record.summary,
                    text=record.clean_text,
                )
            )

            response = (
                self.llm_gateway.generate_text(
                    prompt
                )
            )

            response = (
                response.replace(
                    "```json",
                    "",
                )
                .replace(
                    "```",
                    "",
                )
                .strip()
            )

            start = response.find(
                "{"
            )

            end = (
                response.rfind(
                    "}"
                )
                + 1
            )

            if (
                start != -1
                and end > start
            ):

                response = (
                    response[
                        start:end
                    ]
                )

            try:

                parsed_response = (
                    json.loads(
                        response
                    )
                )

                record.keywords = (
                    parsed_response.get(
                        "keywords",
                        [],
                    )
                )

            except (
                json.JSONDecodeError,
                TypeError,
            ):

                logger.warning(
                    "Failed to parse keywords "
                    "for record %s.",
                    record.record_id,
                )

                record.keywords = []

        logger.info(
            "Keyword extraction completed."
        )

        return knowledge_records