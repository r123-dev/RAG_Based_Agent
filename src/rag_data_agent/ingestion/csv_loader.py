
import pandas as pd
from pathlib import Path


def load_csv(file_path: str | Path) -> pd.DataFrame:
    """
    Read a CSV file and return a Pandas DataFrame.
    """

    file_path = Path(file_path)

    # Check file existence
    if not file_path.exists():
        raise FileNotFoundError(
            f"CSV file not found: {file_path}"
        )

    if file_path.stat().st_size == 0:
        raise ValueError("CSV file is empty")

    # Try common encodings
    encodings = ["utf-8-sig", "utf-8", "cp1252", "latin1"]

    for encoding in encodings:
        try:
            df = pd.read_csv(
                file_path,
                encoding=encoding
            )
            break

        except UnicodeDecodeError:
            continue

        except pd.errors.EmptyDataError:
            raise ValueError("CSV file contains no data")

        except pd.errors.ParserError as e:
            raise ValueError(
                f"Invalid CSV format: {e}"
            ) from e

    else:
        raise ValueError(
            "Unable to decode CSV file"
        )

    # Validate DataFrame
    if df.empty:
        raise ValueError("CSV file has no records")

    if len(df.columns) == 0:
        raise ValueError("CSV file has no columns")

    return df
