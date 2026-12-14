
import pytest

from app.tools.python_tool import PythonTool


def test_python_execution():
    tool = PythonTool()

    result = tool.execute("""
numbers = [10, 20, 30]
print(sum(numbers) / len(numbers))
""")

    assert result["status"] == "success"
    assert result["output"] == "20.0"


def test_reject_import():
    tool = PythonTool()

    with pytest.raises(ValueError):
        tool.execute("import os")


def test_reject_file_access():
    tool = PythonTool()

    with pytest.raises(ValueError):
        tool.execute("open('secret.txt')")


def test_reject_eval():
    tool = PythonTool()

    with pytest.raises(ValueError):
        tool.execute("eval('1 + 1')")


def test_reject_empty_code():
    tool = PythonTool()

    with pytest.raises(ValueError):
        tool.execute("")
