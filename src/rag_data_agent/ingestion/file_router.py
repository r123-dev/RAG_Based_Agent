
from pathlib import Path
from sqlalchemy.orm import Session

from src.rag_data_agent.ingestion.structured_ingestion import (
    process_structured_file
)

from src.rag_data_agent.ingestion.document_ingestion import (
    process_document_file
)


STRUCTURED_EXTENSIONS = {
    ".csv",
    ".xlsx",
    ".xls"
}

DOCUMENT_EXTENSIONS = {
    ".pdf",
    ".docx",
    ".txt"
}


def process_uploaded_file(
    file_path: Path,
    file_id: str,
    db: Session
) -> str:

    """
    Identify uploaded file type and route it
    to the appropriate ingestion pipeline.
    """

    extension = file_path.suffix.lower()

    # CSV / Excel files
    if extension in STRUCTURED_EXTENSIONS:

        result = process_structured_file(
            file_path=file_path,
            file_id=file_id,
            db=db
        )

        return result

    # PDF / DOCX / TXT files
    elif extension in DOCUMENT_EXTENSIONS:

        result = process_document_file(
            file_path=file_path,
            file_id=file_id
        )

        return result

    else:
        raise ValueError(
            f"Unsupported file extension: {extension}"
        )
