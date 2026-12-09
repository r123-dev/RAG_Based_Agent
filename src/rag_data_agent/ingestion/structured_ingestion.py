from pathlib import Path
from sqlalchemy.orm import Session

from src.rag_data_agent.ingestion.csv_loader import load_csv
from src.rag_data_agent.ingestion.excel_loader import load_excel
from src.rag_data_agent.ingestion.preprocessing import preprocess_dataframe
from src.rag_data_agent.databases.tablees import create_dynamic_table


def process_structured_file(
    file_path: Path,
    file_id: str,
    db: Session
) -> str:

    extension = file_path.suffix.lower()

    if extension == ".csv":
        df = load_csv(file_path)

    elif extension in {".xlsx", ".xls"}:
        df = load_excel(file_path)

    else:
        raise ValueError("Unsupported file format")

    # Clean DataFrame
    df = preprocess_dataframe(df)

    # Generate dynamic table name
    table_name = f"dataset_{file_id.replace('-', '_')}"

    # Create PostgreSQL table and insert records
    create_dynamic_table(
        df=df,
        table_name=table_name,
        db=db
    )

    return table_name