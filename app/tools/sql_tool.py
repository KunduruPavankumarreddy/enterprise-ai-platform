from typing import Any

from sqlalchemy import text

from app.database.connection import SessionLocal
from app.tools.base import BaseTool


class SQLTool(BaseTool):
    """
    Tool responsible for executing SQL queries
    against the enterprise database.
    """

    name = "sql"

    description = "Execute SQL queries against the enterprise database."

    def execute(self, query: str) -> dict[str, Any]:
        """
        Execute a SQL query and return structured results.
        """

        if not query or not query.strip():
            raise ValueError("SQL query cannot be empty.")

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