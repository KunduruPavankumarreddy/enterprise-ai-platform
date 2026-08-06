from app.agents.base import BaseAgent
from app.tools.registry import ToolRegistry


class CodeAgent(BaseAgent):
    """
    Agent responsible for executing Python code
    using the Python Tool.
    """

    def __init__(self):
        super().__init__()
        self.registry = ToolRegistry()

    def run(self, code: str):

        python_tool = self.registry.get("python")

        result = python_tool.execute(code)

        return result