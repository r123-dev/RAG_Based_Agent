
import re
import pandas as pd
import numpy as np


def clean_column_name(column_name: str) -> str:
    """
    Convert column names into PostgreSQL-friendly identifiers.

    Examples:
        Product Name  -> product_name
        Sales Amount  -> sales_amount
        Employee-ID   -> employee_id
    """

    column_name = str(column_name).strip().lower()

    # Replace spaces and special characters with underscores
    column_name = re.sub(r"[^a-z0-9_]", "_", column_name)

    # Replace multiple underscores with one
    column_name = re.sub(r"_+", "_", column_name)

    # Remove underscores from beginning and end
    column_name = column_name.strip("_")

    # Handle empty column names
    if not column_name:
        column_name = "column"

    # PostgreSQL identifiers should not start with a number
    if column_name[0].isdigit():
        column_name = f"column_{column_name}"

    # Avoid PostgreSQL's 63-byte identifier limit
    column_name = column_name[:63]

    return column_name


def make_unique_columns(columns):
    """
    Ensure all column names are unique after cleaning.

    Example:
        Name, name, NAME
        becomes:
        name, name_2, name_3
    """

    unique_columns = []
    used_names = set()

    for column in columns:

        cleaned_name = clean_column_name(column)
        unique_name = cleaned_name

        counter = 2

        while unique_name in used_names:
            suffix = f"_{counter}"
            unique_name = cleaned_name[:63 - len(suffix)] + suffix
            counter += 1

        used_names.add(unique_name)
        unique_columns.append(unique_name)

    return unique_columns


def preprocess_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean and standardize CSV/Excel DataFrame
    before dynamic PostgreSQL table creation.
    """

    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a Pandas DataFrame")

    if df.empty:
        raise ValueError("Uploaded file contains no records")

    # Work on a copy to avoid modifying the original DataFrame
    df = df.copy()

    # ------------------------------------------------
    # 1. Clean column names
    # ------------------------------------------------

    df.columns = make_unique_columns(df.columns)

    # ------------------------------------------------
    # 2. Remove completely empty rows
    # ------------------------------------------------

    df = df.dropna(how="all")

    # ------------------------------------------------
    # 3. Remove completely empty columns
    # ------------------------------------------------

    df = df.dropna(axis=1, how="all")

    # ------------------------------------------------
    # 4. Remove leading/trailing spaces from strings
    # ------------------------------------------------

    for column in df.columns:

        if (
            pd.api.types.is_object_dtype(df[column])
            or isinstance(df[column].dtype, pd.StringDtype)
        ):
            df[column] = df[column].map(
                lambda value: value.strip()
                if isinstance(value, str)
                else value
            )

    # ------------------------------------------------
    # 5. Convert Pandas missing values to None
    # ------------------------------------------------

    df = df.replace({np.nan: None})

    # ------------------------------------------------
    # 6. Reset index
    # ------------------------------------------------

    df = df.reset_index(drop=True)

    # ------------------------------------------------
    # 7. Final validation
    # ------------------------------------------------

    if df.empty:
        raise ValueError("No valid records found after preprocessing")

    if len(df.columns) == 0:
        raise ValueError("No valid columns found in uploaded file")

    return df
