import re
from datetime import date, datetime
from decimal import Decimal

import pandas as pd
from pandas.api import types as ptypes

from sqlalchemy import (
    MetaData,
    Table,
    Column,
    Integer,
    BigInteger,
    Float,
    Boolean,
    Date,
    DateTime,
    Numeric,
    Text,
    insert,
)

from sqlalchemy.orm import Session

def clean_column_name(column_name:str)-> str:
    """
    Convert uploaded column names into safe PostgreSQL identifiers
    
    Examples:
        Product Name -> product_name
        Total-Sales  -> total_sales
        2025 Revenue -> col_2025_revenue
    
    """
    name = str(column_name).strip().lower()
    name = re.sub(r"[^a-z0-9_]", "_", name)
    name = re.sub(r"_+", "_", name).strip("_")

    if not name:
        name="unnamed_column"

    if name[0].isdigit():
        name=f"col_{name}"

    return name[:63]


def make_unique_column_names(columns) -> list[str]:
    """
    Clean column names and ensure they are unique.
    """
    result = []
    used = set()

    for column in columns:
        base_name = clean_column_name(column)
        name = base_name
        counter = 1

        while name in used:
            suffix = f"_{counter}"
            name = f"{base_name[:63 - len(suffix)]}{suffix}"
            counter += 1

        used.add(name)
        result.append(name)

    return result


def infer_sqlalchemy_type(series: pd.Series):
    """
    Infer a SQLAlchemy column type from a Pandas Series.
    """

    # Boolean must be checked before integer.
    if ptypes.is_bool_dtype(series):
        return Boolean()

    if ptypes.is_integer_dtype(series):
        non_null = series.dropna()

        if not non_null.empty:
            min_value = int(non_null.min())
            max_value = int(non_null.max())

            if -(2**31) <= min_value and max_value < 2**31:
                return Integer()

            return BigInteger()

        return BigInteger()

    if ptypes.is_float_dtype(series):
        return Float()

    if ptypes.is_datetime64_any_dtype(series):
        return DateTime()

    if ptypes.is_timedelta64_dtype(series):
        return Text()

    # Handle object columns, including columns containing Python dates
    # or Decimal values.
    values = series.dropna()

    if not values.empty:
        sample_types = {type(value) for value in values}

        if sample_types.issubset({datetime, pd.Timestamp}):
            return DateTime()

        if sample_types.issubset({date}):
            return Date()

        if sample_types.issubset({Decimal}):
            return Numeric()

        if sample_types.issubset({bool}):
            return Boolean()

        if sample_types.issubset({int}):
            return BigInteger()

        if sample_types.issubset({float, int}):
            return Float()

    # Text is a safe fallback for mixed or unknown object columns.
    return Text()


def convert_value(value):
    """
    Convert Pandas and NumPy values into Python values
    that SQLAlchemy can insert.
    """

    if value is None:
        return None

    try:
        if pd.isna(value):
            return None
    except (TypeError, ValueError):
        pass

    if isinstance(value, pd.Timestamp):
        return value.to_pydatetime()

    if hasattr(value, "item"):
        return value.item()

    return value


def create_dynamic_table(
    df: pd.DataFrame,
    table_name: str,
    db: Session,
) -> str:
    """
    Dynamically create a PostgreSQL table from a DataFrame
    and insert its records.

    Args:
        df: DataFrame created by csv_loader.py or excel_loader.py
        table_name: Application-generated table name
        db: SQLAlchemy database session

    Returns:
        The created PostgreSQL table name.
    """

    if df.empty:
        raise ValueError("Cannot create a table from an empty DataFrame.")

    # Only allow application-generated SQL identifiers.
    if not re.fullmatch(r"[a-zA-Z_][a-zA-Z0-9_]*", table_name):
        raise ValueError("Invalid table name.")

    if len(table_name.encode("utf-8")) > 63:
        raise ValueError("Table name exceeds PostgreSQL's 63-byte limit.")

    # Use a fresh metadata object for this dynamic table.
    metadata = MetaData()

    # Clean and make uploaded column names unique.
    cleaned_columns = make_unique_column_names(df.columns)

    df = df.copy()
    df.columns = cleaned_columns

    # Create SQLAlchemy column definitions dynamically.
    columns = []

    for column_name in df.columns:
        sql_type = infer_sqlalchemy_type(df[column_name])

        columns.append(
            Column(
                column_name,
                sql_type,
                nullable=True,
            )
        )

    # Build the table definition.
    dynamic_table = Table(
        table_name,
        metadata,
        *columns,
    )

    try:
        # Create the table and insert records in the same transaction.
        connection = db.connection()

        # checkfirst=False ensures an existing table raises an error
        # instead of silently reusing it.
        dynamic_table.create(
            bind=connection,
            checkfirst=False,
        )

        records = [
            {
                column: convert_value(value)
                for column, value in row.items()
            }
            for row in df.to_dict(orient="records")
        ]

        if records:
            connection.execute(
                insert(dynamic_table),
                records,
            )

        db.commit()

        return table_name

    except Exception:
        db.rollback()
        raise

    





