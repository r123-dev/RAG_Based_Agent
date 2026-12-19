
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

    column_name = re.sub(r"[^a-z0-9_]", "_", column_name)

    column_name = re.sub(r"_+", "_", column_name)

    column_name = column_name.strip("_")

    if not column_name:
        column_name = "column"

    if column_name[0].isdigit():
        column_name = f"column_{column_name}"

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

    df = df.copy()


    df.columns = make_unique_columns(df.columns)


    df = df.dropna(how="all")


    df = df.dropna(axis=1, how="all")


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


    df = df.replace({np.nan: None})


    df = df.reset_index(drop=True)


    if df.empty:
        raise ValueError("No valid records found after preprocessing")

    if len(df.columns) == 0:
        raise ValueError("No valid columns found in uploaded file")

    return df
