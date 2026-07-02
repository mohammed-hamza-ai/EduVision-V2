from app.knowledge.models.document import Document
from app.knowledge.schemas.section import Section


class SectionExtractor:
    """
    Extracts logical sections from a document.
    """

    def extract(
        self,
        document: Document,
    ) -> list[Section]:
        """
        Converts a Document into a list of Sections.
        """

        sections: list[Section] = []

        match document.file_type:

            case "pdf":

                for page_number, page in enumerate(
                    document.pages,
                    start=1,
                ):
                    
                    sections.append(
                        Section(
                            source_type="page",
                            source_number=page_number,
                            text=page,
                        )
                    )

            case "docx":

                sections.append(
                    Section(
                        source_type="document",
                        source_number=1,
                        text=document.pages[0],
                    )
                )

        return sections