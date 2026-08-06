from abc import ABC, abstractmethod
from typing import Any


class BaseTool(ABC):
    """
    Abstract base class for all tools.
    """

    name: str
    description: str

    @abstractmethod
    def execute(self, *args, **kwargs) -> Any:
        """
        Execute the tool.
        """
        pass