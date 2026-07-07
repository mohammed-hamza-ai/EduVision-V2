import shutil
from pathlib import Path

from fastapi import (
    APIRouter,
    File,
    HTTPException,
    UploadFile,
)

from app.core.logger import (
    logger,
)
from app.knowledge.builders.knowledge_builder import (
    KnowledgeBuilder,
)
from app.knowledge.services.document_manager import (
    DocumentManager,
)
from uuid import UUID
from app.core.config import (
    Settings,
)
from app.core.dependencies import (
    vector_store,
)

router = APIRouter(
    prefix="/knowledge",
    tags=["Knowledge"],
)

document_manager = (
    DocumentManager()
)

knowledge_builder = (
    KnowledgeBuilder()
)


@router.post(
    "/upload",
)
async def upload_document(
    file: UploadFile = File(...),
):
    """
    Uploads, parses and indexes
    a document.
    """

    logger.info(
        "Uploading document: %s",
        file.filename,
    )

    upload_directory = Path(
        "data/uploads",
    )

    upload_directory.mkdir(
        parents=True,
        exist_ok=True,
    )

    file_path = (
        upload_directory
        / file.filename
    )

    with open(
        file_path,
        "wb",
    ) as buffer:

        shutil.copyfileobj(
            file.file,
            buffer,
        )

    document = None

    try:

        # ---------------------------------
        # Parse document
        # ---------------------------------

        document = (
            document_manager.ingest_document(
                str(file_path),
            )
        )

        document.file_path = str(
            file_path,
        )

        # ---------------------------------
        # Save document
        # ---------------------------------

        document_manager.save_document(
            document,
        )

        # ---------------------------------
        # Update status
        # ---------------------------------

        document_manager.mark_processing(
            document,
        )

        # ---------------------------------
        # Build knowledge
        # ---------------------------------

        knowledge_records = (
            knowledge_builder.build(
                document,
            )
        )

        # ---------------------------------
        # Processing complete
        # ---------------------------------

        document_manager.mark_ready(
            document=document,
            knowledge_record_count=len(
                knowledge_records,
            ),
        )

        logger.info(
            "Knowledge ingestion completed for %s",
            file.filename,
        )

        return {
            "document_id": str(
                document.document_id,
            ),
            "filename": document.filename,
            "knowledge_records": len(
                knowledge_records,
            ),
            "indexed_records": len(
                knowledge_records,
            ),
            "status": document.status.value,
        }

    except Exception as exception:

        logger.exception(
            "Knowledge ingestion failed.",
        )

        if document is not None:

            document_manager.mark_failed(
                document,
            )

        raise HTTPException(
            status_code=500,
            detail=str(
                exception,
            ),
        )
        

@router.get(
    "/documents",
)
def list_documents():
    """
    Returns all uploaded
    documents.
    """

    logger.info(
        "Listing documents."
    )

    documents = (
        document_manager.list_documents()
    )

    return [
        {
            "document_id": str(
                document.document_id,
            ),
            "filename": (
                document.filename
            ),
            "status": (
                document.status.value
            ),
            "page_count": (
                document.metadata.page_count
            ),
            "knowledge_record_count": (
                document.knowledge_record_count
            ),
            "created_at": (
                document.created_at
            ),
        }
        for document in documents
    ]
    
    

@router.get(
    "/documents/{document_id}",
)
def get_document(
    document_id: UUID,
):
    """
    Returns a single document
    by its ID.
    """

    logger.info(
        "Retrieving document: %s",
        document_id,
    )

    document = (
        document_manager.get_document(
            document_id,
        )
    )

    if document is None:

        raise HTTPException(
            status_code=404,
            detail="Document not found.",
        )

    return {
        "document_id": str(
            document.document_id,
        ),
        "filename": (
            document.filename
        ),
        "file_type": (
            document.file_type
        ),
        "status": (
            document.status.value
        ),
        "created_at": (
            document.created_at
        ),
        "metadata": (
            document.metadata
        ),
        "knowledge_record_count": (
            document.knowledge_record_count
        ),
        "images": [
            {
                "page_number": (
                    image.page_number
                ),
                "image_index": (
                    image.image_index
                ),
                "file_path": (
                    image.file_path
                ),
            }
            for image in document.images
        ],
    }
    
    

@router.delete(
    "/documents/{document_id}",
)
def delete_document(
    document_id: UUID,
):
    """
    Deletes a document and all
    associated resources.
    """

    logger.info(
        "Deleting document: %s",
        document_id,
    )

    document = (
        document_manager.get_document(
            document_id,
        )
    )

    if document is None:

        raise HTTPException(
            status_code=404,
            detail="Document not found.",
        )

    document_manager.delete_document(
        document_id,
    )

    logger.info(
        "Document deleted successfully."
    )

    return {
        "message": (
            "Document deleted successfully."
        ),
        "document_id": str(
            document_id,
        ),
    }
    
    
from pathlib import Path

from app.core.config import (
    Settings,
)
from app.core.dependencies import (
    vector_store,
)


@router.get(
    "/statistics",
)
def get_statistics():
    """
    Returns system statistics
    for the knowledge base.
    """

    logger.info(
        "Retrieving knowledge statistics."
    )

    documents = (
        document_manager.list_documents()
    )

    document_count = len(
        documents,
    )

    knowledge_vector_count = (
        vector_store.count(
            collection=Settings.KNOWLEDGE_COLLECTION_NAME,
        )
    )

    memory_vector_count = (
        vector_store.count(
            collection=Settings.MEMORY_COLLECTION_NAME,
        )
    )

    pdf_storage = 0

    image_storage = 0

    for document in documents:

        pdf_path = Path(
            document.file_path,
        )

        if pdf_path.exists():

            pdf_storage += (
                pdf_path.stat().st_size
            )

        for image in document.images:

            image_path = Path(
                image.file_path,
            )

            if image_path.exists():

                image_storage += (
                    image_path.stat().st_size
                )

    return {
        "status": "healthy",

        "documents": (
            document_count
        ),

        "knowledge_vectors": (
            knowledge_vector_count
        ),

        "memory_vectors": (
            memory_vector_count
        ),

        "storage": {

            "pdfs_mb": round(
                pdf_storage / (
                    1024 * 1024
                ),
                2,
            ),

            "images_mb": round(
                image_storage / (
                    1024 * 1024
                ),
                2,
            ),
        },

        "services": {

            "knowledge_vector_db": (
                "connected"
            ),

            "memory_vector_db": (
                "connected"
            ),

            "uploads": (
                "available"
            ),

            "images": (
                "available"
            ),
        },
    }