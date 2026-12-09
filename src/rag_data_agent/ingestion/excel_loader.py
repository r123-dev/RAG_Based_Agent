
import pandas as pd
from pathlib import Path


def load_excel(
    file_path: str | Path,
    sheet_name: str | int = 0
) -> pd.DataFrame:
    """
    Read an Excel file and return a Pandas DataFrame.

    sheet_name:
        0       -> First sheet
        1       -> Second sheet
        "Sales" -> Sheet named Sales
    """

    file_path = Path(file_path)

    # Check file existence
    if not file_path.exists():
        raise FileNotFoundError(
            f"Excel file not found: {file_path}"
        )

    if file_path.stat().st_size == 0:
        raise ValueError("Excel file is empty")

    extension = file_path.suffix.lower()

    if extension not in {".xlsx", ".xls"}:
        raise ValueError(
            "Unsupported Excel file extension"
        )

    try:
        df = pd.read_excel(
            file_path,
            sheet_name=sheet_name
        )

    except ImportError as e:
        raise ImportError(
            "Install the required Excel engine: "
            "pip install openpyxl xlrd"
        ) from e

    except ValueError as e:
        raise ValueError(
            f"Unable to read Excel sheet: {e}"
        ) from e

    # Validate DataFrame
    if df.empty:
        raise ValueError(
            "Selected Excel sheet has no records"
        )

    if len(df.columns) == 0:
        raise ValueError(
            "Excel sheet has no columns"
        )

    return df
