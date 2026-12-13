
import pandas as pd


def convert_to_dataframe(data: list[dict]) -> pd.DataFrame:
    """
    Convert SQL query results into a DataFrame.
    """

    if not data:
        raise ValueError("No data available for analysis.")

    return pd.DataFrame(data)


def get_data_summary(data: list[dict]) -> dict:
    """
    Generate descriptive statistics for numeric columns.
    """

    df = convert_to_dataframe(data)

    numeric_df = df.select_dtypes(include="number")

    if numeric_df.empty:
        return {
            "message": "No numeric columns available.",
            "row_count": len(df),
            "columns": list(df.columns)
        }

    summary = numeric_df.describe().to_dict()

    return {
        "row_count": len(df),
        "column_count": len(df.columns),
        "columns": list(df.columns),
        "statistics": summary
    }


def calculate_aggregate(
    data: list[dict],
    column: str,
    operation: str
):
    """
    Perform aggregate calculations on a numeric column.

    Supported operations:
    sum, mean, min, max, count, median
    """

    df = convert_to_dataframe(data)

    if column not in df.columns:
        raise ValueError(f"Column not found: {column}")

    if not pd.api.types.is_numeric_dtype(df[column]):
        raise ValueError("Selected column must be numeric.")

    operations = {
        "sum": lambda x: x.sum(),
        "mean": lambda x: x.mean(),
        "min": lambda x: x.min(),
        "max": lambda x: x.max(),
        "count": lambda x: x.count(),
        "median": lambda x: x.median()
    }

    if operation not in operations:
        raise ValueError("Unsupported aggregate operation.")

    return {
        "column": column,
        "operation": operation,
        "result": operations[operation](df[column])
    }


def group_and_aggregate(
    data: list[dict],
    group_column: str,
    value_column: str,
    operation: str = "sum"
) -> list[dict]:
    """
    Group data by one column and aggregate another column.
    """

    df = convert_to_dataframe(data)

    if group_column not in df.columns:
        raise ValueError(f"Column not found: {group_column}")

    if value_column not in df.columns:
        raise ValueError(f"Column not found: {value_column}")

    if not pd.api.types.is_numeric_dtype(df[value_column]):
        raise ValueError("Value column must be numeric.")

    if operation not in {"sum", "mean", "min", "max", "count"}:
        raise ValueError("Unsupported aggregation operation.")

    result = (
        df.groupby(group_column, dropna=False)[value_column]
        .agg(operation)
        .reset_index()
    )

    return result.to_dict(orient="records")


def get_missing_values(data: list[dict]) -> dict:
    """
    Find missing values in each column.
    """

    df = convert_to_dataframe(data)

    missing = df.isnull().sum()

    return {
        column: int(count)
        for column, count in missing.items()
    }


def get_correlation(data: list[dict]) -> dict:
    """
    Calculate correlations between numeric columns.
    """

    df = convert_to_dataframe(data)

    numeric_df = df.select_dtypes(include="number")

    if numeric_df.shape[1] < 2:
        return {
            "message": "At least two numeric columns are required."
        }

    correlation = numeric_df.corr()

    return correlation.to_dict()
