import os
from uuid import UUID

from docx import Document as DocxDocument

from app.knowledge.models.document import Document
from app.knowledge.models.image import Image
from app.knowledge.models.metadata import DocumentMetadata
from app.knowledge.parsers.base_parser import BaseParser
from docx.opc.constants import RELATIONSHIP_TYPE

class DOCXParser(BaseParser):
    """
    Parses a Microsoft Word document into the
    canonical Document representation.
    """

    def parse(
        self,
        file_path: str,
        document_id: UUID,
    ) -> Document:
        """
        Parses a DOCX file into a Document.
        """

        docx = DocxDocument(file_path)

        # ---------- Extract Text ----------
        text = "\n".join(
            paragraph.text
            for paragraph in docx.paragraphs
            if paragraph.text.strip()
        )

        pages = [text]

        # ---------- Extract Images ----------
        images: list[Image] = []

        image_directory = (
            f"data/images/{document_id}"
        )

        os.makedirs(
            image_directory,
            exist_ok=True,
        )

        image_index = 1

        for relationship in docx.part.rels.values():

            # Ignore everything except embedded images
            if relationship.reltype != RELATIONSHIP_TYPE.IMAGE:
                continue

            # Skip externally linked images
            if relationship.is_external:
                continue

            image = relationship.target_part
            
            extension = (
                image.content_type.split("/")[-1]
            )

            image_filename = (
                f"image_{image_index}.{extension}"
            )

            image_path = os.path.join(
                image_directory,
                image_filename,
            )

            with open(
                image_path,
                "wb",
            ) as image_file:
                image_file.write(
                    image.blob
                )

            images.append(
                Image(
                    document_id=document_id,
                    page_number=1,
                    image_index=image_index,
                    file_path=image_path,
                )
            )

            image_index += 1

        # ---------- Metadata ----------
        properties = docx.core_properties

        metadata = DocumentMetadata(
            title=properties.title
            or os.path.splitext(
                os.path.basename(file_path)
            )[0],
            author=properties.author,
            subject=properties.subject,
            keywords=[],
            page_count=len(pages),
            file_size=os.path.getsize(
                file_path
            ),
        )

        return Document(
            document_id=document_id,
            filename=os.path.basename(
                file_path
            ),
            file_type="docx",
            metadata=metadata,
            pages=pages,
            images=images,
        )