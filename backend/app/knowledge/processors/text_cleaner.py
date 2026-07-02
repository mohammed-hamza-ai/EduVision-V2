import re
from app.knowledge.models.knowledge_record import (
    KnowledgeRecord,
)

class TextCleaner:
    """
    Cleans and normalizes extracted document text.
    """

    def clean(
        self,
        text: str,
    ) -> str:
        """
        Cleans extracted text while preserving
        its semantic meaning.
        """

        # Normalize line endings
        text = text.replace(
            "\r\n",
            "\n",
        ).replace(
            "\r",
            "\n",
        )

        # Trim whitespace on each line while preserving blank lines
        text = "\n".join(
            line.strip()
            for line in text.splitlines()
        )
        # Collapse multiple spaces
        text = re.sub(
            r"[ \t]+",
            " ",
            text,
        )

        # Collapse excessive blank lines
        text = re.sub(
        r"\n{3,}",
        "\n\n",
        text,
    )

        cleaned_text = text.strip()

        return cleaned_text