from app.memory.memory_service import MemoryService
from app.services.llm import LLMService
from app.tools.registry import ToolRegistry


class Container:
    """
    Central dependency container.
    """

    def __init__(self):

        self.llm = LLMService()

        self.tool_registry = ToolRegistry()

        self.memory = MemoryService()


container = Container()