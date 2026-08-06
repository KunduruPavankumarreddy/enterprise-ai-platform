from typing import Any

from app.tools.base import BaseTool


class SearchTool(BaseTool):
    """
    Tool responsible for searching external information.

    This is a placeholder implementation.
    Later we'll integrate Tavily, Serper, or another search provider.
    """

    name = "web_search"

    description = "Search the web for external information."

    def execute(self, query: str) -> Any:
        """
        Execute a web search.

        Parameters
        ----------
        query : str
            Search query.

        Returns
        -------
        Any
            Search results.
        """

        print(f"Searching the web for:\n{query}")

        # TODO:
        # Replace with Tavily / Serper / Brave Search API

        return {
            "status": "success",
            "results": []
        }