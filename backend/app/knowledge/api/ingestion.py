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

router = APIRouter(
    prefix="/knowledge",
    tags=["Knowledge"],
)

document_manager = DocumentManager()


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

    document = (
        document_manager.ingest_document(
            str(file_path)
        )
    )

    logger.info(
        f"Document uploaded successfully: {file.filename}"
    )

    return {
        "document_id": str(
            document.document_id
        ),
        "filename": document.filename,
        "title": document.metadata.title,
        "page_count": document.metadata.page_count,
        "image_count": len(
            document.images
        ),
        "status": "parsed",
    }