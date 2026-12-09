
from pathlib import Path

from src.rag_data_agent.ingestion.pdf_extractor import (
    extract_pdf_text
)

from src.rag_data_agent.ingestion.docx_extractor import (
    extract_docx_text
)

from src.rag_data_agent.ingestion.chunking import (
    split_text_into_chunks
)

from src.rag_data_agent.ingestion.embeddings import (
    store_chunks
)


def extract_txt_text(file_path: Path) -> str:
    """
    Extract text from a TXT file.
    """
    try:
        text = file_path.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError as exc:
        raise ValueError(
            "TXT file must be UTF-8 encoded."
        ) from exc

    if not text.strip():
        raise ValueError("TXT file is empty.")

    return text


def process_document_file(
    file_path: Path,
    file_id: str
) -> str:
    """
    Complete document ingestion pipeline:

    1. Extract text
    2. Split text into chunks
    3. Generate embeddings
    4. Store chunks in ChromaDB
    """

    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(
            f"Document not found: {file_path}"
        )

    extension = file_path.suffix.lower()

    # STEP 1: Extract text
    if extension == ".pdf":
        extracted_text = extract_pdf_text(file_path)

    elif extension == ".docx":
        extracted_text = extract_docx_text(file_path)

    elif extension == ".txt":
        extracted_text = extract_txt_text(file_path)

    else:
        raise ValueError(
            f"Unsupported document format: {extension}"
        )

    # STEP 2: Split extracted text into chunks
    chunks = split_text_into_chunks(
        text=extracted_text,
        chunk_size=1000,
        chunk_overlap=200
    )

    if not chunks:
        raise ValueError(
            "Document did not produce any text chunks."
        )

    # STEP 3: Generate embeddings and store in ChromaDB
    stored_count = store_chunks(
        chunks=chunks,
        file_id=file_id,
        source=file_path.name
    )

    return (
        f"Successfully processed {file_path.name}. "
        f"Created and stored {stored_count} chunks."
    )
