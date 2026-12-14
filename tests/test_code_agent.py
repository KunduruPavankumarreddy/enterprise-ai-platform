
from unittest.mock import Mock

from app.agents.code import CodeAgent
from app.models.code import CodeOutput


def test_code_agent_generates_and_executes_code():
    agent = CodeAgent()

    agent.llm = Mock()
    agent.registry = Mock()

    agent.llm.generate_structured.return_value = CodeOutput(
        code="print(sum([10, 20, 30]) / 3)",
        explanation="Calculate the average."
    )

    agent.registry.get.return_value.execute.return_value = {
        "status": "success",
        "output": "20.0"
    }

    result = agent.run("Calculate the average of 10, 20, and 30.")

    assert result["execution"]["output"] == "20.0"
    assert result["code"] == "print(sum([10, 20, 30]) / 3)"

    agent.llm.generate_structured.assert_called_once()
    agent.registry.get.assert_called_once_with("python")
