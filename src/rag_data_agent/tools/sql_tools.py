from src.rag_data_agent.databases.postgres import engine

from sqlalchemy import text
import re
from sqlalchemy.exc import SQLAlchemyError


MAX_ROWS=500

def execute_readonly_query(query: str) -> str:
    """ Basic validation for read-only PostgreSQL queries."""

    if query is None or not query.strip():
        raise ValueError("Query cannot be empty.")

    query = query.strip()

    # Remove trailing semicolon
    query = query.rstrip(";").strip()

    # Only SELECT and WITH queries are allowed
    if not re.match(r"^(SELECT|WITH)\b", query, re.IGNORECASE):
        raise ValueError("Only SELECT queries are allowed.")

    if ";" in query:
        raise ValueError("Multiple SQL statements are not allowed.")
    if "--" in query or "/*" in query:
        raise ValueError("SQL comments are not allowed.")

    # Reject common write/DDL operations and dangerous functions.
    forbidden = re.compile(
        r"\b(INSERT|UPDATE|DELETE|DROP|ALTER|CREATE|TRUNCATE|"
        r"GRANT|REVOKE|COPY|CALL|DO|EXECUTE|"
        r"PG_SLEEP|PG_READ_FILE|PG_WRITE_FILE|"
        r"NEXTVAL|SETVAL|LO_IMPORT|LO_EXPORT)\b",
        re.IGNORECASE,
    )

    if forbidden.search(query):
        raise ValueError("Unsafe SQL operation detected.")

    return query


def execute_readonly_query(query: str) -> list[dict]:
    """
    Execute a validated read-only query.

    Returns:
        List of dictionaries containing query results.
    """

    query = execute_readonly_query(query)

    # Enforce a result limit.
    query = f"""
        SELECT *
        FROM ({query}) AS limited_results
        LIMIT {MAX_ROWS}
    """

    try:
        with engine.connect() as connection:

            # Read-only transaction at the database level.
            with connection.begin():
                connection.execute(
                    text("SET TRANSACTION READ ONLY")
                )

                result = connection.execute(
                    text(query),
                    execution_options={"timeout": 30}
                )

                rows = result.mappings().all()

                return [dict(row) for row in rows]

    except SQLAlchemyError as exc:
        raise RuntimeError(
            "Database query execution failed."
        ) from exc

