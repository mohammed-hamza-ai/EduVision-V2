import re
from copy import deepcopy
from app.core.logger import logger

from app.knowledge.schemas.section import Section


class ParagraphChunker:
    """
    Splits Sections into paragraph-level Sections.
    """

    MIN_CHUNK_LENGTH = 100
    MAX_CHUNK_WORDS = 300

    def chunk(
        self,
        section: Section,
    ) -> list[Section]:
        """
        Splits a Section into paragraph Sections.
        """

        text = section.text

        if not text.strip():
            return []

        # Normalize line endings
        text = text.replace(
            "\r\n",
            "\n",
        ).replace(
            "\r",
            "\n",
        )

        paragraphs = [
            paragraph.strip()
            for paragraph in re.split(
                r"\n\s*\n",
                text,
            )
            if paragraph.strip()
        ]

        paragraphs = self._merge_small_paragraphs(
            paragraphs,
        )

        paragraphs = self._split_large_paragraphs(
            paragraphs,
        )

        chunked_sections: list[Section] = []

        for chunk_index, paragraph in enumerate(
            paragraphs,
            start=1,
        ):
            chunk = deepcopy(section)

            chunk.text = paragraph
            chunk.chunk_index = chunk_index

            chunked_sections.append(
                chunk
            )
        
        logger.debug(
            f"Page {section.source_number}: "
            f"{len(chunked_sections)} chunks created."
        )

        return chunked_sections

    def _merge_small_paragraphs(
        self,
        paragraphs: list[str],
    ) -> list[str]:
        """
        Merges very small paragraphs with
        adjacent paragraphs.
        """

        merged: list[str] = []

        i = 0

        while i < len(paragraphs):

            paragraph = paragraphs[i]

            if (
                len(paragraph) < self.MIN_CHUNK_LENGTH
                and i < len(paragraphs) - 1
            ):
                paragraph += (
                    "\n\n"
                    + paragraphs[i + 1]
                )
                i += 1

            elif (
                len(paragraph) < self.MIN_CHUNK_LENGTH
                and merged
            ):
                merged[-1] += (
                    "\n\n"
                    + paragraph
                )

            else:
                merged.append(
                    paragraph
                )

            i += 1

        return merged

    def _split_large_paragraphs(
        self,
        paragraphs: list[str],
    ) -> list[str]:
        """
        Splits oversized paragraphs into
        sentence-aware chunks.
        """

        split_paragraphs: list[str] = []

        for paragraph in paragraphs:

            if (
                len(paragraph.split())
                <= self.MAX_CHUNK_WORDS
            ):
                split_paragraphs.append(
                    paragraph
                )
                continue

            sentences = re.split(
                r"(?<=[.!?])\s+",
                paragraph,
            )

            current_chunk: list[str] = []
            current_word_count = 0

            for sentence in sentences:

                sentence_word_count = len(
                    sentence.split()
                )

                if (
                    current_word_count
                    + sentence_word_count
                    > self.MAX_CHUNK_WORDS
                ):
                    split_paragraphs.append(
                        " ".join(
                            current_chunk
                        )
                    )

                    current_chunk = [
                        sentence
                    ]

                    current_word_count = (
                        sentence_word_count
                    )

                else:

                    current_chunk.append(
                        sentence
                    )

                    current_word_count += (
                        sentence_word_count
                    )

            if current_chunk:

                split_paragraphs.append(
                    " ".join(
                        current_chunk
                    )
                )

        return split_paragraphs