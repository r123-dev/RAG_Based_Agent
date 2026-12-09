
from pathlib import Path
from docx import Document


def extract_docx_text(file_path: str | Path) -> str:
    """
    Extract text from a DOCX document.
    """

    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(f"DOCX not found: {file_path}")

    if file_path.suffix.lower() != ".docx":
        raise ValueError("File must be a DOCX document.")

    document = Document(str(file_path))

    extracted_content = []

    # Extract paragraphs
    for paragraph in document.paragraphs:
        text = paragraph.text.strip()

        if text:
            extracted_content.append(text)

    # Extract tables
    for table_index, table in enumerate(document.tables, start=1):
        extracted_content.append(
            f"\n[Table {table_index}]"
        )

        for row in table.rows:
            row_values = [
                cell.text.strip().replace("\n", " ")
                for cell in row.cells
            ]

            extracted_content.append(" | ".join(row_values))

    if not extracted_content:
        raise ValueError("No extractable text found in DOCX.")

    return "\n".join(extracted_content)
