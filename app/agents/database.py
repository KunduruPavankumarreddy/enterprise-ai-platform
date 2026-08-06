from app.agents.base import BaseAgent
from app.tools.registry import ToolRegistry


class DatabaseAgent(BaseAgent):
    """
    Agent responsible for executing SQL queries using the SQL Tool.
    """

    def __init__(self):
        super().__init__()
        self.registry = ToolRegistry()

    def run(self, sql_query: str):
        """
        Execute a SQL query through the SQL Tool.
        """

        sql_tool = self.registry.get("sql")

        result = sql_tool.execute(sql_query)

        return result