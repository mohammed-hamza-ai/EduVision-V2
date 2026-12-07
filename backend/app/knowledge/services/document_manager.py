from pathlib import Path
from uuid import UUID, uuid4
import shutil
from app.core.constants import (
    UNSUPPORTED_DOCUMENT_TYPE_ERROR,
)
from app.core.exceptions import (
    EduVisionError,
)
from app.core.logger import (
    logger,
)
from app.knowledge.models.document import (
    Document,
)
from app.knowledge.models.processing_status import (
    ProcessingStatus,
)
from app.knowledge.parsers.parser_factory import (
    ParserFactory,
)
from app.knowledge.store.document_store import (
    document_store,
)
from app.core.config import Settings
from app.core.dependencies import (
    vector_store,
)
from fastapi import (
    HTTPException,
    status,
)



class DocumentManager:
    """
    Manages the complete
    document lifecycle.

    Responsibilities:
    - Validate documents.
    - Parse documents.
    - Manage document state.
    - Delegate persistence
      to the DocumentStore.
    """

    SUPPORTED_EXTENSIONS = {
        ".pdf",
        ".docx",
        ".pptx",
        ".epub",
    }

    def __init__(
        self,
    ) -> None:
        """
        Initializes the document
        manager.
        """

        self.store = (
            document_store
        )
        
        self.vector_store = (
            vector_store
        )

    def _require_document(
        self,
        user_id: UUID,
        document_id: UUID,
    ) -> Document:
        """
        Retrieves a document and
        verifies that it belongs
        to the authenticated user.
        """

        logger.info(
            "Validating document ownership."
        )

        document = (
            self._get_document(
                document_id,
            )
        )

        if document is None:

            logger.warning(
                "Document %s not found.",
                document_id,
            )

            raise HTTPException(
                status_code=(
                    status.HTTP_404_NOT_FOUND
                ),
                detail=(
                    "Document not found."
                ),
            )

        if (
            document.user_id
            != user_id
        ):

            logger.warning(
                "Unauthorized access to document %s.",
                document_id,
            )

            raise HTTPException(
                status_code=(
                    status.HTTP_403_FORBIDDEN
                ),
                detail=(
                    "You do not have permission "
                    "to access this document."
                ),
            )

        logger.info(
            "Document ownership verified."
        )

        return document


    def ingest_document(
        self,
        user_id: UUID,
        file_path: str,
        document_id: UUID,
        original_filename: str,
    ) -> Document:
        """
        Parses a document into its
        canonical representation.
        """

        logger.info(
            "Ingesting document: %s",
            file_path,
        )

        self._validate_document(
            file_path,
        )

        parser = (
            ParserFactory.get_parser(
                file_path,
            )
        )

        document = parser.parse(
            file_path=file_path,
            document_id=document_id,
            user_id=user_id,
            original_filename = original_filename,
        )

        document.file_path = file_path
        
        logger.info(
            "Document parsed successfully: %s",
            document.document_id,
        )

        return document
    

    def save_document(
        self,
        document: Document,
    ) -> None:
        """
        Saves a document.
        """

        logger.info(
            "Saving document: %s",
            document.document_id,
        )

        self.store.save(
            document,
        )


    def _get_document(
        self,
        document_id: UUID,
    ) -> Document | None:
        """
        Retrieves a document from
        the document store.
        """

        logger.info(
            "Retrieving document: %s",
            document_id,
        )

        return self.store.get(
            document_id,
        )
        
    def get_document(
        self,
        user_id: UUID,
        document_id: UUID,
    ) -> Document:
        """
        Returns a document after
        verifying ownership.
        """

        logger.info(
            "Retrieving document: %s",
            document_id,
        )

        document = (
            self._require_document(
                user_id,
                document_id,
            )
        )

        logger.info(
            "Document retrieved: %s",
            document_id,
        )

        return document
    

    def list_documents(
        self,
    ) -> list[Document]:
        """
        Returns all stored
        documents.
        """

        logger.info(
            "Listing documents."
        )

        return self.store.list_all()

    def update_document(
        self,
        document: Document,
    ) -> None:
        """
        Updates an existing
        document.
        """

        logger.info(
            "Updating document: %s",
            document.document_id,
        )

        self.store.update(
            document,
        )

    def delete_document(
        self,
        user_id: UUID,
        document_id: UUID,
    ) -> None:
        """
        Deletes a document and all
        associated resources.
        """

        logger.info(
            "Deleting document: %s",
            document_id,
        )

        document = (
            self._require_document(
                user_id,
                document_id,
            )
        )

        # ----------------------------------
        # Delete uploaded PDF
        # ----------------------------------

        self._delete_uploaded_file(
            document,
        )

        # ----------------------------------
        # Delete knowledge vectors
        # ----------------------------------

        self.vector_store.delete_by_document_id(
            document_id=str(
                document.document_id,
            ),
            collection=(
                Settings.KNOWLEDGE_COLLECTION_NAME
            ),
        )

        # ----------------------------------
        # Delete extracted images
        # ----------------------------------

        self._delete_extracted_images(
            document,
        )

        # ----------------------------------
        # Delete document metadata
        # ----------------------------------

        self.store.delete(
            document_id,
        )

        logger.info(
            "Document deleted successfully."
        )

    def mark_processing(
        self,
        document: Document,
    ) -> None:
        """
        Marks a document as
        being processed.
        """

        logger.info(
            "Marking document as PROCESSING."
        )

        document.status = (
            ProcessingStatus.PROCESSING
        )

        self.update_document(
            document,
        )

    def mark_ready(
        self,
        document: Document,
        knowledge_record_count: int,
    ) -> None:
        """
        Marks a document as
        successfully processed.
        """

        logger.info(
            "Marking document as READY."
        )

        document.status = (
            ProcessingStatus.READY
        )

        document.knowledge_record_count = (
            knowledge_record_count
        )

        self.update_document(
            document,
        )

    def mark_failed(
        self,
        document: Document,
    ) -> None:
        """
        Marks a document as
        failed.
        """

        logger.info(
            "Marking document as FAILED."
        )

        document.status = (
            ProcessingStatus.FAILED
        )

        self.update_document(
            document,
        )

    def _validate_document(
        self,
        file_path: str,
    ) -> None:
        """
        Validates a document
        before parsing.
        """

        path = Path(
            file_path,
        )

        if not path.exists():

            logger.error(
                "Document not found."
            )

            raise EduVisionError(
                "Document not found.",
                status_code=404,
            )

        extension = (
            path.suffix.lower()
        )

        if (
            extension
            not in self.SUPPORTED_EXTENSIONS
        ):

            logger.error(
                "Unsupported document type: %s",
                extension,
            )

            raise EduVisionError(
                UNSUPPORTED_DOCUMENT_TYPE_ERROR,
                status_code=400,
            )
        

    def _delete_uploaded_file(
        self,
        document: Document,
    ) -> None:
        """
        Deletes the uploaded file
        from disk.
        """

        logger.info(
            "Deleting uploaded file: %s",
            document.file_path,
        )

        file_path = Path(
            document.file_path,
        )

        if file_path.exists():

            file_path.unlink()

            logger.info(
                "Uploaded file deleted."
            )

        else:

            logger.warning(
                "Uploaded file not found: %s",
                document.file_path,
            )
            
            
    def _delete_extracted_images(
        self,
        document: Document,
    ) -> None:
        """
        Deletes all extracted images
        belonging to a document.
        """

        logger.info(
            "Deleting extracted images..."
        )

        image_directory = (
            Path("data/images")
            / str(document.document_id)
        )

        if image_directory.exists():

            shutil.rmtree(
                image_directory,
            )

            logger.info(
                "Extracted images deleted."
            )

        else:

            logger.warning(
                "Image directory not found."
            )
            
            
    def list_user_documents(
        self,
        user_id: UUID,
    ) -> list[Document]:
        """
        Returns all documents
        belonging to the authenticated
        user.
        """

        logger.info(
            "Listing documents for user: %s",
            user_id,
        )

        return [
            document
            for document in self.store.list_all()
            if document.user_id == user_id
        ]