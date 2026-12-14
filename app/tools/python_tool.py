
import ast
from typing import Any

from app.tools.base import BaseTool


class PythonTool(BaseTool):
    """
    Restricted Python execution tool.
    """

    name = "python"
    description = "Execute validated Python code."

    ALLOWED_NODES = {
        ast.Module,
        ast.Expr,
        ast.Constant,
        ast.Name,
        ast.Load,
        ast.Store,
        ast.Assign,
        ast.BinOp,
        ast.UnaryOp,
        ast.Add,
        ast.Sub,
        ast.Mult,
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.Pow,
        ast.USub,
        ast.UAdd,
        ast.List,
        ast.Tuple,
        ast.Dict,
        ast.Set,
        ast.Subscript,
        ast.Slice,
        ast.Compare,
        ast.Eq,
        ast.NotEq,
        ast.Lt,
        ast.LtE,
        ast.Gt,
        ast.GtE,
        ast.BoolOp,
        ast.And,
        ast.Or,
        ast.Not,
        ast.IfExp,
        ast.Call,
    }

    ALLOWED_FUNCTIONS = {
        "print",
        "len",
        "sum",
        "min",
        "max",
        "round",
        "abs",
        "sorted",
        "range",
    }

    def validate(self, code: str) -> None:
        if not code or not code.strip():
            raise ValueError("Python code cannot be empty.")

        try:
            tree = ast.parse(code)
        except SyntaxError as error:
            raise ValueError("Invalid Python syntax.") from error

        for node in ast.walk(tree):
            if type(node) not in self.ALLOWED_NODES:
                raise ValueError(
                    f"Unsupported Python operation: {type(node).__name__}"
                )

            if isinstance(node, ast.Call):
                if not isinstance(node.func, ast.Name):
                    raise ValueError("Only direct function calls are allowed.")

                if node.func.id not in self.ALLOWED_FUNCTIONS:
                    raise ValueError(
                        f"Function not allowed: {node.func.id}"
                    )

    def execute(self, code: str) -> Any:
        self.validate(code)

        output = []

        def capture_print(*values):
            output.append(" ".join(str(value) for value in values))

        safe_builtins = {
            name: __builtins__[name]
            if isinstance(__builtins__, dict)
            else getattr(__builtins__, name)
            for name in self.ALLOWED_FUNCTIONS
            if name != "print"
        }
        safe_builtins["print"] = capture_print

        exec(
            compile(ast.parse(code), "<generated-code>", "exec"),
            {"__builtins__": safe_builtins},
            {},
        )

        return {
            "status": "success",
            "output": "\n".join(output),
        }
