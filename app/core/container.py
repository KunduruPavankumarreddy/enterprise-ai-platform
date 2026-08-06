from app.services.llm import LLMService
from app.tools.registry import ToolRegistry


class Container:
    """
    Central dependency container.

    Creates shared application services.
    """

    def __init__(self):

        self.llm = LLMService()

        self.tool_registry = ToolRegistry()


container = Container()