from typing import Dict

from app.tools.base import BaseTool
from app.tools.sql_tool import SQLTool
from app.tools.search_tool import SearchTool
from app.tools.python_tool import PythonTool

class ToolRegistry:

    def __init__(self):
        self._tools: Dict[str, BaseTool] = {}

        self.register(SQLTool())
        self.register(SearchTool())
        self.register(PythonTool())
        
    def register(self, tool: BaseTool):
        self._tools[tool.name] = tool

    def get(self, name: str) -> BaseTool:
        return self._tools[name]

    def list_tools(self):
        return list(self._tools.keys())