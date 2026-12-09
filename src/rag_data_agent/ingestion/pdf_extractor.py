
from pathlib import Path
from pypdf import PdfReader


def extract_pdf_text(file_path: str | Path) -> str:
    """
    Extract text from a PDF file.
    """

    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(f"PDF not found: {file_path}")

    if file_path.suffix.lower() != ".pdf":
        raise ValueError("File must be a PDF.")

    reader = PdfReader(str(file_path))

    if reader.is_encrypted:
        raise ValueError("Encrypted PDFs are not supported.")

    extracted_pages = []

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""

        if text.strip():
            extracted_pages.append(
                f"\n[Page {page_number}]\n{text}"
            )

    if not extracted_pages:
        raise ValueError(
            "No extractable text found. The PDF may contain scanned images."
        )

    return "\n".join(extracted_pages)
