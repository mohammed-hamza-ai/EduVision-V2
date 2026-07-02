from app.knowledge.models.document import Document
from app.knowledge.schemas.section import Section


class ImageMapper:
    """
    Maps extracted document images to their
    corresponding sections.
    """

    def map(
        self,
        document: Document,
        sections: list[Section],
    ) -> list[Section]:
        """
        Associates images with each section.
        """

        match document.file_type:

            case "pdf":

                for section in sections:

                    section.images = [
                        image
                        for image in document.images
                        if image.page_number
                        == section.source_number
                    ]

            case "docx":

                if sections:
                    sections[0].images = (
                        document.images
                    )

        return sections