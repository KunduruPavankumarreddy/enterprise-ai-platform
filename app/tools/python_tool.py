from typing import Any

from app.tools.base import BaseTool


class PythonTool(BaseTool):
    """
    Tool responsible for executing Python code.

    Placeholder implementation.
    Later this will execute code inside a secure sandbox.
    """

    name = "python"

    description = "Execute Python code."

    def execute(self, code: str) -> Any:
        """
        Execute Python code.
        """

        print("Executing Python Code:\n")
        print(code)

        # TODO:
        # Execute inside a secure sandbox.
        # Return execution output.

        return {
            "status": "success",
            "output": None
        }