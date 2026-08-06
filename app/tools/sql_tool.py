from typing import Any

from app.tools.base import BaseTool


class SQLTool(BaseTool):
    """
    Tool responsible for executing SQL queries.

    This is a placeholder implementation.
    Later it will connect to PostgreSQL using SQLAlchemy.
    """

    name = "sql"

    description = "Execute SQL queries against the enterprise database."

    def execute(self, query: str) -> Any:
        """
        Execute a SQL query.

        Parameters
        ----------
        query : str
            SQL query to execute.

        Returns
        -------
        Any
            Query result.
        """

        print(f"Executing SQL Query:\n{query}")

        # TODO:
        # Replace with actual PostgreSQL execution
        # using SQLAlchemy.

        return {
            "status": "success",
            "rows": []
        }