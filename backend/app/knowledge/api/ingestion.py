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
from uuid import (
    UUID, 
    uuid4,
)
from app.core.config import (
    Settings,
)
from app.core.dependencies import (
    vector_store,
)
from app.conversation.services.container import (
    conversation_service,
)
from app.knowledge.retrievers.image_retriever import (
    ImageRetriever,
)
from app.knowledge.retrievers.knowledge_retriever import (
    KnowledgeRetriever,
)
from app.knowledge.schemas.image_request import (
    ImageRequest,
)
from app.knowledge.models.retrieved_image import (
    RetrievedImage,
)
from app.knowledge.retrievers.web_image_retriever import (
    WebImageRetriever,
)
from app.knowledge.schemas.web_image_response import WebImageResponse
from app.knowledge.retrievers.animation_retriever import (
    AnimationRetriever,
)
from app.knowledge.schemas.animation import (
    AnimationResponse,
)
from fastapi import (
    Depends,
)

from app.auth.dependencies.auth_dependency import (
    get_current_user,
)
from app.users.models.user import (
    User,
)
import fitz
from app.usage.usage_manager import usage_manager

router = APIRouter(
    prefix="/knowledge",
    tags=["Knowledge"],
)

MAX_PDF_SIZE_MB = 20
MAX_PDF_PAGES = 100

document_manager = (
    DocumentManager()
)

knowledge_builder = (
    KnowledgeBuilder()
)
knowledge_retriever = KnowledgeRetriever()

image_retriever = ImageRetriever()

web_image_retriever = (
    WebImageRetriever()
)

animation_retriever = (
    AnimationRetriever()
)

@router.post(
    "/upload",
)
def upload_document(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user)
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

    # Preserve the original filename for display
    original_filename = Path(
        (file.filename or "").replace("\\", "/")
    ).name

    if not original_filename:
        raise HTTPException(
            status_code=400,
            detail="Invalid filename.",
        )

    if Path(original_filename).suffix.lower() != ".pdf":
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported.",
        )

    # Generate document identity
    document_id = uuid4()

    # Generate physical storage filename
    file_path = upload_directory / f"{document_id}.pdf"

    with open(
        file_path,
        "wb",
    ) as buffer:

        shutil.copyfileobj(
            file.file,
            buffer,
        )

        file_size_mb = (
            file_path.stat().st_size
            / (1024 * 1024)
        )

        if file_size_mb > MAX_PDF_SIZE_MB:

            file_path.unlink(
                missing_ok=True,
            )

            logger.warning(
                "PDF rejected. File size: %.2f MB",
                file_size_mb,
            )

            raise HTTPException(
                status_code=413,
                detail=(
                    "PDF exceeds the "
                    f"{MAX_PDF_SIZE_MB} MB "
                    "demo limit."
                ),
            )


        try:

            with fitz.open(
                file_path,
            ) as pdf:

                page_count = len(
                    pdf,
                )

        except Exception:

            file_path.unlink(
                missing_ok=True,
            )

            raise HTTPException(
                status_code=400,
                detail="Invalid PDF file.",
            )


        if page_count > MAX_PDF_PAGES:

            file_path.unlink(
                missing_ok=True,
            )

            logger.warning(
                "PDF rejected. Page count: %d",
                page_count,
            )

            raise HTTPException(
                status_code=413,
                detail=(
                    "PDF exceeds the "
                    f"{MAX_PDF_PAGES}-page "
                    "demo limit."
                ),
            )


        logger.info(
            "PDF validated: %.2f MB, %d pages.",
            file_size_mb,
            page_count,
        )

        # ---------------------------------
        # Reserve PDF upload allowance
        # ---------------------------------

        reserved = usage_manager.begin_pdf_upload(
            current_user.user_id
        )

        if not reserved:
            file_path.unlink(missing_ok=True)

            raise HTTPException(
                status_code=429,
                detail="You have reached your lifetime PDF upload limit of 2.",
            )

    document = None

    try:

        # ---------------------------------
        # Parse document
        # ---------------------------------

        document = document_manager.ingest_document(
            user_id=current_user.user_id,
            document_id=document_id,
            file_path=str(file_path),
            original_filename=original_filename,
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

        usage_manager.complete_pdf_upload(
            current_user.user_id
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

    except HTTPException:
        if document is not None:
            document_manager.mark_failed(document)

        usage_manager.cancel_pdf_upload(
            current_user.user_id
        )

        file_path.unlink(missing_ok=True)
        raise

    except Exception:
        logger.exception("Knowledge ingestion failed.")

        if document is not None:
            document_manager.mark_failed(document)

        usage_manager.cancel_pdf_upload(
            current_user.user_id
        )

        file_path.unlink(missing_ok=True)

        raise HTTPException(
            status_code=500,
            detail="Document ingestion failed.",
        )


@router.post(
    "/images/pdf",
    response_model=list[RetrievedImage],
)
def retrieve_relevant_images(
    request: ImageRequest,
    current_user: User = Depends(
        get_current_user,
    ),
):
    """
    Retrieves the most relevant
    PDF images for the selected
    assistant message.
    """

    logger.info(
        "Retrieving relevant PDF images."
    )

    conversation = (
        conversation_service.get_conversation(
            user_id=current_user.user_id,
            conversation_id=request.conversation_id,
        )
    )
    
    if not conversation.document_ids:

        logger.info(
            "Conversation has no associated documents."
        )

        return []

    query = (
        conversation_service.get_query_for_message(
            user_id=current_user.user_id,
            conversation_id=request.conversation_id,
            message_id=request.message_id,
        )
    )

    knowledge = (
        knowledge_retriever.retrieve(
            query=query,
            document_ids=conversation.document_ids,
        )
    )

    images = (
        image_retriever.retrieve(
            knowledge=knowledge,
            user_id=current_user.user_id,
        )
    )

    logger.info(
        "Retrieved %d relevant image(s).",
        len(images),
    )

    return images 
  

@router.get(
    "/documents",
)
def list_documents(
    current_user: User = Depends(
        get_current_user,
    ),
):
    """
    Returns all uploaded
    documents belonging to
    the authenticated user.
    """

    logger.info(
        "Listing documents."
    )

    documents = (
        document_manager.list_user_documents(
            current_user.user_id,
        )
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
    current_user: User = Depends(
        get_current_user,
    ),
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
            user_id=current_user.user_id,
            document_id=document_id,
        )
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
    current_user: User = Depends(
        get_current_user,
    ),
):
    """
    Deletes a document and all
    associated resources.
    """

    logger.info(
        "Deleting document: %s",
        document_id,
    )

    document_manager.delete_document(
        user_id=current_user.user_id,
        document_id=document_id,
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

@router.get(
    "/statistics",
)
def get_statistics(
        current_user: User = Depends(
            get_current_user,
        ),
    ):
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
    
    
@router.post(
    "/images/web",
    response_model=WebImageResponse,
)
def retrieve_web_images(
    request: ImageRequest,
    current_user: User = Depends(
        get_current_user,
    ),
):
    """
    Retrieves relevant web images
    for the selected assistant
    message.
    """

    logger.info(
        "Retrieving relevant web images."
    )

    conversation = (
        conversation_service.get_conversation(
            user_id=current_user.user_id,
            conversation_id=request.conversation_id,
        )
    )

    query = (
        conversation_service.get_query_for_message(
            user_id=current_user.user_id,
            conversation_id=request.conversation_id,
            message_id=request.message_id,
        )
    )

    if conversation.document_ids:

        logger.info(
            "Using RAG pipeline for web image retrieval."
        )

        knowledge = (
            knowledge_retriever.retrieve(
                query=query,
                document_ids=conversation.document_ids,
            )
        )

        images = (
            web_image_retriever.retrieve(
                knowledge=knowledge,
            )
        )

    else:

        logger.info(
            "No associated documents found. "
            "Using conversation query for web image retrieval."
        )

        images = (
            web_image_retriever.search(
                query=query,
            )
        )

    logger.info(
        "Retrieved %d web image(s).",
        len(images),
    )

    return WebImageResponse(
        images=images,
    )
@router.post(
    "/animations",
    response_model=AnimationResponse,
)
def retrieve_animations(
    request: ImageRequest,
    current_user: User = Depends(
        get_current_user,
    ),
):
    """
    Retrieves relevant animations
    for the selected assistant
    message.
    """

    logger.info(
        "Retrieving relevant animations."
    )

    conversation = (
        conversation_service.get_conversation(
            user_id=current_user.user_id,
            conversation_id=request.conversation_id,
        )
    )

    query = (
        conversation_service.get_query_for_message(
            user_id=current_user.user_id,
            conversation_id=request.conversation_id,
            message_id=request.message_id,
        )
    )

    if conversation.document_ids:

        logger.info(
            "Using RAG pipeline for animation retrieval."
        )

        knowledge = (
            knowledge_retriever.retrieve(
                query=query,
                document_ids=conversation.document_ids,
            )
        )

        animations = (
            animation_retriever.retrieve(
                knowledge=knowledge,
            )
        )

    else:

        logger.info(
            "No associated documents found. "
            "Using conversation query for animation retrieval."
        )

        animations = (
            animation_retriever.search(
                query=query,
            )
        )

    logger.info(
        "Retrieved %d animation(s).",
        len(
            animations,
        ),
    )

    return AnimationResponse(
        animations=animations,
    )