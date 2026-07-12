from pathlib import Path

from app.core.logger import (
    logger,
)
from app.knowledge.models.retrieval_result import (
    RetrievalResult,
)
from app.knowledge.models.retrieved_image import (
    RetrievedImage,
)
from app.knowledge.services.document_manager import (
    DocumentManager,
)
from uuid import UUID

class ImageRetriever:
    """
    Retrieves images corresponding
    to retrieved knowledge records.
    """

    def __init__(
        self,
    ) -> None:
        """
        Initializes the image
        retriever.
        """

        self.document_manager = (
            DocumentManager()
        )

    def retrieve(
        self,
        knowledge: list[RetrievalResult],
        user_id: UUID,
    ) -> list[RetrievedImage]:
        """
        Retrieves image references
        associated with the retrieved
        knowledge.
        """

        logger.info(
            "Retrieving image references..."
        )

        retrieved_images: list[
            RetrievedImage
        ] = []

        seen = set()

        for record in knowledge:

            document = (
                self.document_manager.get_document(
                    user_id=user_id,
                    document_id=record.document_id,
                )
            )

            if document is None:
                continue

            for image in document.images:

                if (
                    image.page_number
                    != record.source_number
                ):
                    continue

                key = (
                    image.document_id,
                    image.page_number,
                    image.image_index,
                )

                if key in seen:
                    continue

                seen.add(
                    key,
                )

                image_name = Path(
                    image.file_path
                ).name

                retrieved_images.append(
                    RetrievedImage(
                        document_id=image.document_id,
                        filename=document.filename,
                        page_number=image.page_number,
                        image_index=image.image_index,
                        image_url=(
                            f"/images/"
                            f"{image.document_id}/"
                            f"{image_name}"
                        ),
                    )
                )

        logger.info(
            "Retrieved %d image reference(s).",
            len(
                retrieved_images,
            ),
        )

        return retrieved_images