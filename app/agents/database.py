from app.agents.base import BaseAgent
from app.database.schema import DatabaseSchema
from app.database.validator import SQLValidator
from app.models.sql import SQLGenerationOutput
from app.prompts.database import DATABASE_SQL_PROMPT


class DatabaseAgent(BaseAgent):
    """
    Agent responsible for converting natural-language requests
    into SQL and executing them against the enterprise database.
    """

    def __init__(self):
        super().__init__()
        self.schema_service = DatabaseSchema()
        self.validator = SQLValidator()

    def generate_sql(self, query: str) -> str:
        """
        Generate a read-only SQL query from a natural-language request.
        """

        if not query or not query.strip():
            raise ValueError("Database query cannot be empty.")

        schema = self.schema_service.get_schema()

        prompt = DATABASE_SQL_PROMPT.format(
            schema=schema,
            query=query,
        )

        result = self.llm.generate_structured(
            prompt,
            SQLGenerationOutput,
        )

        return result.sql

    def run(self, query: str):
        """
        Generate SQL, validate it, and execute it through SQLTool.
        """

        sql_query = self.generate_sql(query)

        self.validator.validate(sql_query)

        sql_tool = self.registry.get("sql")

        result = sql_tool.execute(sql_query)

        return {
            "sql": sql_query,
            "result": result,
        }