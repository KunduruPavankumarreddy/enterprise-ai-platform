import re


class SQLValidator:
    """
    Validates SQL queries before they reach the database.
    """

    FORBIDDEN_KEYWORDS = {
        "INSERT",
        "UPDATE",
        "DELETE",
        "DROP",
        "ALTER",
        "CREATE",
        "TRUNCATE",
        "REPLACE",
        "MERGE",
    }

    def validate(self, query: str) -> None:
        if not query or not query.strip():
            raise ValueError("SQL query cannot be empty.")

        normalized_query = query.strip().upper()

        # Only allow SELECT statements.
        if not normalized_query.startswith("SELECT"):
            raise ValueError("Only SELECT queries are allowed.")

        # Reject multiple SQL statements.
        statements = [statement.strip() for statement in query.split(";") if statement.strip()]

        if len(statements) > 1:
            raise ValueError("Multiple SQL statements are not allowed.")

        # Reject dangerous SQL keywords.
        for keyword in self.FORBIDDEN_KEYWORDS:
            pattern = rf"\b{re.escape(keyword)}\b"

            if re.search(pattern, normalized_query):
                raise ValueError(
                    f"SQL query contains forbidden keyword: {keyword}"
                )