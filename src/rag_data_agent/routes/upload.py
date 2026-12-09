
from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from sqlalchemy.orm import Session
from pathlib import Path
from datetime import datetime, timezone
import uuid
import shutil

from src.rag_data_agent.databases.postgres import get_db
from src.rag_data_agent.schemas.upload_schema import UploadResponse
from src.rag_data_agent.ingestion.file_router import process_uploaded_file


router = APIRouter(
    prefix="/api",
    tags=["upload"]
)

UPLOAD_DIR = Path("storage/uploads")

ALLOWED_EXTENSIONS = {
    ".csv", ".xlsx", ".xls",
    ".pdf", ".docx", ".txt"
}


@router.post("/upload", response_model=UploadResponse, status_code=201)
async def upload_file(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):

    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="Filename is required"
        )

    extension = Path(file.filename).suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Unsupported file format"
        )

    file_id = str(uuid.uuid4())

    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

    file_path = UPLOAD_DIR / f"{file_id}{extension}"

    try:
        with file_path.open("wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # Process file using ingestion pipeline
        result = process_uploaded_file(
            file_path=file_path,
            file_id=file_id,
            db=db
        )

        category = (
            "structured"
            if extension in {".csv", ".xlsx", ".xls"}
            else "unstructured"
        )

        return UploadResponse(
            file_id=file_id,
            filename=file.filename,
            file_type=extension.lstrip("."),
            file_category=category,
            status="completed",
            message=result,
            uploaded_at=datetime.now(timezone.utc)
        )

    except HTTPException:
        raise

    except Exception as e:
        db.rollback()

        if file_path.exists():
            file_path.unlink()

        raise HTTPException(
            status_code=500,
            detail=f"File processing failed: {str(e)}"
        )

    finally:
        await file.close()
