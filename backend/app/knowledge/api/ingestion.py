import shutil
from pathlib import Path

from fastapi import (
    APIRouter,
    File,
    UploadFile,
)

from app.core.logger import logger
from app.knowledge.services.document_manager import (
    DocumentManager,
)
from app.knowledge.builders.knowledge_builder import (
    KnowledgeBuilder,
)


router = APIRouter(
    prefix="/knowledge",
    tags=["Knowledge"],
)

document_manager = DocumentManager()
knowledge_builder = KnowledgeBuilder()

@router.post("/upload")
async def upload_document(
    file: UploadFile = File(...),
):
    """
    Uploads and ingests a single document.
    """

    logger.info(
        f"Uploading document: {file.filename}"
    )

    upload_directory = Path(
        "data/uploads"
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

    # Parse document
    document = (
        document_manager.ingest_document(
            str(file_path)
        )
    )

    # Build knowledge records
    knowledge_records = (
        knowledge_builder.build(
            document
        )
    )
    
    # ---------------------------------------------------------
    # Temporary Keyword Parser Test
    # ---------------------------------------------------------

    # ---------------------------------------------------------
    logger.info(
        f"Knowledge ingestion completed for {file.filename}"
    )

    return {
        "document_id": str(
            document.document_id
        ),
        "filename": document.filename,
        "knowledge_records": len(
            knowledge_records
        ),
        "indexed_records": len(
            knowledge_records
        ),
        "status": "processed",
    }