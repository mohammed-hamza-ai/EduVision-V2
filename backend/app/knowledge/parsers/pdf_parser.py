import os
from uuid import UUID

import fitz

from app.knowledge.models.document import Document
from app.knowledge.models.image import Image
from app.knowledge.models.metadata import DocumentMetadata
from app.knowledge.parsers.base_parser import BaseParser
from app.core.logger import logger

class PDFParser(BaseParser):
    """
    Parses a PDF document into the canonical Document representation.
    """

    def parse(
        self,
        file_path: str,
        document_id: UUID,
        user_id: UUID,
    ) -> Document:
        """
        Parses a PDF file into a Document.
        """

        pages: list[str] = []
        images: list[Image] = []

        image_directory = (
            f"data/images/{document_id}"
        )

        os.makedirs(
            image_directory,
            exist_ok=True,
        )

        with fitz.open(file_path) as pdf:

            # ---------- Extract Text & Images ----------
            for page_number, page in enumerate(pdf):

                # Extract page text
                text = page.get_text()

                pages.append(text)

                # Extract page images
                image_list = page.get_images(
                    full=True
                )
            
                for image_index, image in enumerate(image_list):

                    xref = image[0]

                    image_data = pdf.extract_image(
                        xref
                    )

                    image_bytes = image_data[
                        "image"
                    ]

                    image_ext = image_data[
                        "ext"
                    ]

                    image_filename = (
                        f"page_{page_number + 1}"
                        f"_image_{image_index + 1}"
                        f".{image_ext}"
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
                            image_bytes
                        )

                    images.append(
                        Image(
                            document_id=document_id,
                            page_number=page_number + 1,
                            image_index=image_index + 1,
                            file_path=image_path,
                        )
                    )
            logger.info(
                    f"Parsed PDF: {len(pages)} pages, "
                    f"{len(images)} images extracted."
                )
            
            pdf_metadata = pdf.metadata
            
            title = pdf_metadata.get("title")

            if not title:
                title = os.path.splitext(
                    os.path.basename(file_path)
                )[0]

            metadata = DocumentMetadata(
                title=title,
                
                author=pdf_metadata.get(
                    "author"
                ),
                subject=pdf_metadata.get(
                    "subject"
                ),
                keywords=[
                    keyword.strip()
                    for keyword in pdf_metadata.get(
                        "keywords",
                        "",
                    ).split(",")
                    if keyword.strip()
                ],
                page_count=len(pdf),
                file_size=os.path.getsize(
                    file_path
                ),
            )

        return Document(
            document_id=document_id,
            user_id=user_id,
            filename=os.path.basename(
                file_path
            ),
            file_type="pdf",
            metadata=metadata,
            pages=pages,
            images=images,
        )