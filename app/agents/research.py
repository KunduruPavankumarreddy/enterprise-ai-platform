from app.agents.base import BaseAgent
from app.tools.registry import ToolRegistry


class ResearchAgent(BaseAgent):
    """
    Agent responsible for gathering external information
    using the Search Tool.
    """

    def __init__(self):
        super().__init__()
        self.registry = ToolRegistry()

    def run(self, query: str):
        """
        Execute a web search.
        """

        search_tool = self.registry.get("web_search")

        result = search_tool.execute(query)

        return result