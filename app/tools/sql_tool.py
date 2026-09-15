from typing import Any

from sqlalchemy import text

from app.database.connection import SessionLocal
from app.tools.base import BaseTool


class SQLTool(BaseTool):
    """
    Tool responsible for executing read-only SQL queries
    against the enterprise database.
    """

    name = "sql"

    description = "Execute read-only SQL queries against the enterprise database."

    def execute(self, query: str) -> dict[str, Any]:
        """
        Execute a read-only SQL query and return structured results.
        """

        if not query or not query.strip():
            raise ValueError("SQL query cannot be empty.")

        normalized_query = query.strip().upper()

        if not normalized_query.startswith("SELECT"):
            raise ValueError("Only SELECT queries are allowed.")

        with SessionLocal() as session:
            result = session.execute(text(query))

            rows = [
                dict(row._mapping)
                for row in result
            ]

            return {
                "status": "success",
                "rows": rows,
            }