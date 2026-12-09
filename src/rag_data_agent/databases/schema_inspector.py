
from sqlalchemy import inspect
from sqlalchemy.orm import Session


def get_database_schema(db: Session) -> dict:
    """
    Retrieve all table names, columns and data types
    from the connected PostgreSQL database.
    """

    inspector = inspect(db.get_bind())

    schema = {}

    # Get all table names
    table_names = inspector.get_table_names()

    for table_name in table_names:

        columns = inspector.get_columns(table_name)

        column_details = []

        for column in columns:

            column_details.append({
                "column_name": column["name"],
                "data_type": str(column["type"]),
                "nullable": column["nullable"],
                "primary_key": column.get("primary_key", False)
            })

        schema[table_name] = column_details

    return schema


def get_table_schema(db: Session, table_name: str) -> dict:
    """
    Retrieve schema information for one specific table.
    """

    inspector = inspect(db.get_bind())

    if table_name not in inspector.get_table_names():
        raise ValueError(f"Table '{table_name}' does not exist")

    columns = inspector.get_columns(table_name)

    return {
        "table_name": table_name,
        "columns": [
            {
                "column_name": column["name"],
                "data_type": str(column["type"]),
                "nullable": column["nullable"]
            }
            for column in columns
        ]
    }


def format_schema_for_agent(db: Session) -> str:
    """
    Convert database schema into readable text
    that can be passed to the SQL Agent prompt.
    """

    schema = get_database_schema(db)

    schema_text = ""

    for table_name, columns in schema.items():

        schema_text += f"\nTable: {table_name}\n"
        schema_text += "Columns:\n"

        for column in columns:

            schema_text += (
                f"- {column['column_name']} "
                f"({column['data_type']})\n"
            )

    return schema_text
